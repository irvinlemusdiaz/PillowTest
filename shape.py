from PIL import Image, ImageDraw

#create a new image

image = Image.new('RGB', (1000, 600), color = 'white')   

#draw shapes

draw = ImageDraw.Draw(image)
draw.rectangle(
    ((0,0), (100,200)),
     fill = 'blue',
     outline='green')

draw.ellipse(
    xy = (200, 50, 400, 250),
    fill = 'red',
    outline='black')

draw.line(
    xy = [(500, 50), (700, 250), (900, 50), (500, 50)],
    fill = 'purple',
    width = 5)
image.show()