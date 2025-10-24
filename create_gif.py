import imageio.v3 as iio

filenames = ['images/spiderman1.png', 'images/spiderman2.png', 'images/spiderman3.png']
images = [ ]

for filename in filenames:
    images.append(iio.imread(filename))

iio.imwrite('spiderman.gif', images, duration=500, loop=0)
