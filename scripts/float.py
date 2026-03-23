#!/usr/bin/env python3
"""
Floating transparent Kurisu pixel art — desktop pet style.
Borderless, always-on-top, transparent window with text caption.
Drag to move (position saved). Double-click to dismiss.
"""

import sys
import os
import json
import platform

if platform.system() != "Darwin":
    print("Error: float.py requires macOS (uses AppKit). On other platforms, use generate.py --output to save PNG only.", file=sys.stderr)
    sys.exit(1)

import AppKit
from AppKit import (
    NSApplication, NSWindow, NSImageView, NSImage, NSFont,
    NSWindowStyleMaskBorderless, NSBackingStoreBuffered,
    NSFloatingWindowLevel, NSWindowCollectionBehaviorCanJoinAllSpaces,
    NSWindowCollectionBehaviorStationary,
    NSImageScaleProportionallyUpOrDown, NSTimer,
    NSScreen, NSAnimationContext, NSView, NSTextField,
    NSMutableParagraphStyle, NSParagraphStyleAttributeName,
    NSFontAttributeName, NSForegroundColorAttributeName,
)
from Foundation import NSMakeRect, NSPoint, NSMutableAttributedString
import objc

POSITION_FILE = os.path.expanduser("~/.kurisu-float-pos.json")
TEXT_H = 32


def save_pos(x, y):
    try:
        with open(POSITION_FILE, 'w') as f:
            json.dump({"x": int(x), "y": int(y)}, f)
    except Exception:
        pass


def load_pos():
    try:
        with open(POSITION_FILE) as f:
            d = json.load(f)
            return float(d["x"]), float(d["y"])
    except Exception:
        return None


class DraggableView(NSImageView):
    _win = objc.ivar()
    _startPt = objc.ivar()

    def acceptsFirstMouse_(self, event):
        return True

    def mouseDown_(self, event):
        if event.clickCount() >= 2:
            self._win.fadeOut_(None)
        else:
            self._startPt = event.locationInWindow()

    def mouseDragged_(self, event):
        if self._startPt is None:
            return
        cur = event.locationInWindow()
        o = self._win.frame().origin
        self._win.setFrameOrigin_(NSPoint(
            o.x + cur.x - self._startPt.x,
            o.y + cur.y - self._startPt.y,
        ))

    def mouseUp_(self, event):
        o = self._win.frame().origin
        save_pos(o.x, o.y)


class FloatingWindow(NSWindow):

    def initWithArgs_(self, args):
        image = NSImage.alloc().initWithContentsOfFile_(args["image"])
        if image is None:
            print(f"Error: Cannot load {args['image']}", file=sys.stderr)
            sys.exit(1)

        iw, ih = image.size().width, image.size().height

        # Scale to target height
        target_h = args.get("height", 300)
        scale = target_h / ih
        w = int(iw * scale)
        h = target_h

        text = args.get("text", "")
        has_text = bool(text)
        total_h = h + (TEXT_H if has_text else 0)

        # Position: saved > mouse cursor fallback > center of screen
        screen = NSScreen.mainScreen().frame()
        saved = load_pos()
        if saved:
            x, y = saved
        else:
            # Default: center of main screen
            x = (screen.size.width - w) / 2
            y = (screen.size.height - total_h) / 2

        self = objc.super(FloatingWindow, self).initWithContentRect_styleMask_backing_defer_(
            NSMakeRect(x, y, w, total_h),
            NSWindowStyleMaskBorderless,
            NSBackingStoreBuffered,
            False,
        )
        if not self:
            return None

        self.setOpaque_(False)
        self.setBackgroundColor_(AppKit.NSColor.clearColor())
        self.setHasShadow_(True)
        self.setLevel_(NSFloatingWindowLevel)
        self.setCollectionBehavior_(
            NSWindowCollectionBehaviorCanJoinAllSpaces | NSWindowCollectionBehaviorStationary
        )

        # Container
        box = NSView.alloc().initWithFrame_(NSMakeRect(0, 0, w, total_h))
        self.setContentView_(box)

        # Image
        iv = DraggableView.alloc().initWithFrame_(NSMakeRect(0, TEXT_H if has_text else 0, w, h))
        iv.setImage_(image)
        iv.setImageScaling_(NSImageScaleProportionallyUpOrDown)
        iv._win = self
        box.addSubview_(iv)

        # Text label — use a background view + centered text field
        if has_text:
            # Dark background container
            bg = NSView.alloc().initWithFrame_(NSMakeRect(0, 0, w, TEXT_H))
            bg.setWantsLayer_(True)
            bg.layer().setBackgroundColor_(
                AppKit.NSColor.colorWithCalibratedRed_green_blue_alpha_(
                    0.1, 0.08, 0.15, 0.88
                ).CGColor()
            )
            box.addSubview_(bg)

            # Text field sized to font, centered vertically in bg
            font = NSFont.fontWithName_size_("PingFang SC Semibold", 13) or NSFont.boldSystemFontOfSize_(13)
            font_h = 18  # approximate line height for 13pt CJK
            y_offset = (TEXT_H - font_h) / 2

            tf = NSTextField.alloc().initWithFrame_(NSMakeRect(0, y_offset, w, font_h))
            tf.setBezeled_(False)
            tf.setEditable_(False)
            tf.setSelectable_(False)
            tf.setDrawsBackground_(False)
            tf.setTextColor_(AppKit.NSColor.colorWithCalibratedRed_green_blue_alpha_(
                0.95, 0.85, 0.72, 1.0
            ))
            tf.setFont_(font)
            tf.setAlignment_(AppKit.NSTextAlignmentCenter)
            tf.setStringValue_(text)
            bg.addSubview_(tf)

        self._dur = args.get("duration", 10)
        return self

    def show(self):
        self.makeKeyAndOrderFront_(None)
        self.setAlphaValue_(0.0)
        NSAnimationContext.beginGrouping()
        NSAnimationContext.currentContext().setDuration_(0.4)
        self.animator().setAlphaValue_(1.0)
        NSAnimationContext.endGrouping()

        if self._dur > 0:
            NSTimer.scheduledTimerWithTimeInterval_target_selector_userInfo_repeats_(
                self._dur, self, objc.selector(self.fadeOut_, signature=b'v@:@'), None, False
            )

    def fadeOut_(self, timer):
        save_pos(self.frame().origin.x, self.frame().origin.y)
        NSAnimationContext.beginGrouping()
        NSAnimationContext.currentContext().setDuration_(0.8)
        self.animator().setAlphaValue_(0.0)
        NSAnimationContext.endGrouping()
        NSTimer.scheduledTimerWithTimeInterval_target_selector_userInfo_repeats_(
            1.0, self, objc.selector(self.quit_, signature=b'v@:@'), None, False
        )

    def quit_(self, timer):
        NSApplication.sharedApplication().terminate_(None)

    def canBecomeKeyWindow(self):
        return True


def main():
    import argparse
    p = argparse.ArgumentParser()
    p.add_argument("image")
    p.add_argument("--text", default="")
    p.add_argument("--duration", type=float, default=15)
    p.add_argument("--height", type=int, default=300, help="Window height in points")
    p.add_argument("--reset-pos", action="store_true")
    a = p.parse_args()

    if not os.path.exists(a.image):
        print(f"Not found: {a.image}", file=sys.stderr)
        sys.exit(1)

    if a.reset_pos and os.path.exists(POSITION_FILE):
        os.unlink(POSITION_FILE)

    app = NSApplication.sharedApplication()
    app.setActivationPolicy_(AppKit.NSApplicationActivationPolicyAccessory)

    win = FloatingWindow.alloc().initWithArgs_({
        "image": a.image, "text": a.text,
        "duration": a.duration, "height": a.height,
    })
    win.show()
    app.run()


if __name__ == "__main__":
    main()
