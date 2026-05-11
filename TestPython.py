# import urllib3 as url
import requests
from bs4 import BeautifulSoup

URL= "https://docs.google.com/document/d/e/2PACX-1vTMOmshQe8YvaRXi6gEPKKlsC6UpFJSMAk4mQjLm_u1gmHdVVTaeh7nBNFBRlui0sTZ-snGwZM4DBCT/pub"


def extractHtmlContent(htmlFile)-> str:
    """
    Extracts  from the Html file the contents from the table. 
    Returns a string of every caracter and digit in the table
    """
    soup = BeautifulSoup(htmlFile.text, "html.parser")
    tableContent = soup.find("table").get_text(separator="\n", strip=True)
    tableElements=tableContent.replace("\n","")
    elements=""
    for char in tableElements:
        if char =="█" or char =="▀" or char.isdigit():
            elements+=char
        else:
            continue
    return elements

def decodeHtmlDoc(url)->str:
    """
    Pulls the html file from a url. Then creates a 2D matrix 
    out of the string respresenting table contents.
    Return a 2D matrix, each sub list represents a point in the matrix.
    """
    response = requests.get(url)
    tableContent= extractHtmlContent(response)
    content=[]
    pixel=[]
    i=0
    j=0
    for char in tableContent:
        if i <3:
            i+=1
        else:
            i=1
            content.append(pixel)
            pixel=[]
        if j+1==len(tableContent):
            content.append(pixel)
        pixel.append(char)
        j+=1

    return content
    
def biggestNum2DList(table, coord="x")->int:
    """
    Finds the maximum for x or y coordinate from a 2D Matrix.
    Returns the maxmimum as an integer
    """
    largest=table[0][0]
    match coord:
        case "x":
            for row in table:
                if row[0]>largest : #only pick x coordinates
                    largest=row[0]
            return int(largest)
        case "y":
            for row in table:
                if row[2]>largest: #only pick y coordinates
                    largest=row[2]
            return int(largest)

def getPrintMatrix(matrix)->list[str]:
    """
    Creates a list of caracters to print in the right order.
    Fills gaps from the missing 2D matrix points.
    Returns a list of caracters.
    """
    xMax=biggestNum2DList(matrix,"x")
    yMax=biggestNum2DList(matrix,"y")
    printMatrix=[]
    pixel=0
    while pixel<=xMax*yMax:
        for j in range(yMax,0,-1):
            y=yMax-round(int(pixel/xMax))
            for i in range(0,xMax+1):
                x=pixel%(xMax+1)
                index=findIndex2D(matrix,str(x),str(y))
                if index==-1:
                    printMatrix.append(" ")
                else:
                    printMatrix.append(matrix[index][1])
                pixel+=1
            printMatrix.append("\n")

            
    return printMatrix

def findIndex2D(data, search1, search2):
    """
    Finds the index of the coordinate x (search1) and y (search2)
    returns the index if coordinates are found in the matrix
    returns -1 if coordinates not found
    """
    for i, e in enumerate(data):
        f=e
        d=i

        if (search1==e[0] and search2==e[2]):
            return i
        
    return -1
            
def decodePrint(url):
    printMatrix=getPrintMatrix(decodeHtmlDoc(url))
    for character in printMatrix:
        print(character,end="")

        

decodePrint(URL)



