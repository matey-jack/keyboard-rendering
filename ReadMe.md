
The goal of this project is to render various keyboards conforming to the layout in a giving KLE.json file – the format of https://www.keyboard-layout-editor.com/

We use Blender on Windows and its Python API to create the key objects in the scene from their data in the KLE file.

The first keyboard should be in the style of the [NuPhy Air](./nuphy_air75.png) or LOFREE Flow and use the layout [Thumbs Up 15/4](./Thumbs%20Up%2015_4.json).

The first version should use Choc v1 spacing for the keys.

## Other planned keyboards

Two visualization styles:
 - stand-alone keyboard with Choc v1 keys, or "regular spaced" low-profile keys like Choc v2, Gateron etc.
 - a laptop with typical laptop-like keys (Thinkpad or Framework make good examples).

For the laptop we only do the Thumbs Up 15/4 layout, optionally with an off-set full-size arrow cluster, for which only the right Ctrl key is removed. The arrow keys will be "outside the box" not only vertically as they are already on may laptops, but also horizontally. So out laptop will need to have a wide-enough margin on the side of the keyboard. The upper part of which can be used for the speakers.
I see that Apple's laptops have function keys the same size as others, with a 1.5u Escape key, just like the Thumbs Up! So we'll make one variant like that!
Another variant will have smaller funtion keys, maybe even with subvariants for slightly space f-keys like Dell or bunche-up like Thinkpad. In any case, the space on the right will be used for volume control keys and maybe on/off button or fingerprint reader, not for nav keys... because those are already in the center of the board.

For the free-standing keyboard we'll have lots of variants:
 - Full-size Thumbs Up 16/5 with function keys and knob.
 - 15/4 with and without function row.
 - 14/3 and 13/2 always without function row, but optionally with a slot in the back to use as a phone or tablet stand.

In total, this makes 1 + 2 + 2×2 = 7 variants for the stand-alone keyboard.  
