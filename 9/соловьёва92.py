from PIL import Image
image = Image.open('mel2.jpg')
image.show()
res = image.reduce(3)
res.save('mel2,1.jpg')
res2 = image.transpose(Image.FLIP_LEFT_RIGHT)
res2.save('mel2,2.jpg')
res3 = image.transpose(Image.FLIP_TOP_BOTTOM)
res3.save('mel.jpg')