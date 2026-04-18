from PIL import Image
from PIL import ImageFilter
for i in range(1, 6):
    img = Image.open('salates' + str(i) + '.jpg')
    res = img.filter(ImageFilter.SHARPEN)
    res.save('D:/UserFolders/Desktop/лаба 9/Новая папка/' + str(i) + 'sharp.jpg')

