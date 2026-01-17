# ------------------------------------------------------------
# Global variables
# ------------------------------------------------------------
theDetails = []
theSize = 0

# ------------------------------------------------------------
# Subprograms
# ------------------------------------------------------------
def getImageDetails ():
    width = 0
    height = 0
    colours = 0
    details = []

    width = int (input ("Enter image width in pixels: "))
    height = int (input ("Enter image height in pixels: "))
    colours = int (input ("Enter colour depth in bits: "))

    details.append (width)
    details.append (height)
    details.append (colours)

    return details

def calculateImageSize (pWidth, pHeight, pColourDepth):
    size = 0
    size = pWidth * pHeight * pColourDepth
    return size

def outputToUser (pImageSize):
    print ("Your image is " + str(pImageSize) + " bits")


# NEW PROCEDURE

def convertSize (pBits):

    bytes_value = pBits / 8
    

    kib = bytes_value / 1024
    

    mib = kib / 1024

    # Output formatted to 2 decimal places
    print(f"Size in KiB: {kib:.2f} KiB")
    print(f"Size in MiB: {mib:.2f} MiB")


theDetails = getImageDetails()
theSize = calculateImageSize(theDetails[0],
                             theDetails[1],
                             theDetails[2])

outputToUser(theSize)
convertSize(theSize)
