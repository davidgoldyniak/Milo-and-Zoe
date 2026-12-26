import long10 as L, cairocffi as c, math
W,H=L.W,L.H
s=c.ImageSurface(c.FORMAT_ARGB32,W,H);x=c.Context(s)
L.draw_long(x,L.S[27],L.DUR[27]-1,L.DUR[27],L.start[27]+L.DUR[27]-1)
x.select_font_face("DejaVu Sans",c.FONT_SLANT_NORMAL,c.FONT_WEIGHT_BOLD)
def txt(t,size,y,fill,stroke,lw):
    x.set_font_size(size);e=x.text_extents(t);x.move_to((W-e[2])/2,y);x.text_path(t)
    L.rgb(x,stroke);x.set_line_width(lw);x.stroke_preserve();L.rgb(x,fill);x.fill()
txt("Zoe & Milo",190,260,"FFFFFF","8B3A1A",26)
txt("The Winter Lantern",105,420,"FFE066","8B3A1A",20)
s.flush();s.write_to_png("thumb10_full.png")
