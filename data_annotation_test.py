# import urllib3 as url
import requests
from bs4 import BeautifulSoup

URL= "https://docs.google.com/document/d/e/2PACX-1vSvM5gDlNvt7npYHhp_XfsJvuntUhq184By5xO_pA4b_gCWeXb6dM6ZxwN8rE6S4ghUsCj2VKR21oEP/pub"


def extractHtmlContent(htmlFile)-> list[str]:
    """
    Extracts  from the Html file the contents from the table. 
    Returns a 2D matrix containing the table contents.
    """
    soup = BeautifulSoup(htmlFile.text, "html.parser")

    matrix = []

    for tr in soup.find_all("tr"):
        cells = [td.get_text(strip=True) for td in tr.find_all("td")]

        if len(cells) == 3 and cells[0].isdigit() and cells[2].isdigit():
            matrix.append(cells)

    return matrix


    
def biggestNum2DList(table, coord="x")->int:
    """
    Finds the maximum for x or y coordinate from a 2D Matrix.
    Returns the maxmimum as an integer
    """
    largest=0
    match coord:
        case "x":
            for row in table:
                if int(row[0])>largest : #only pick x coordinates
                    largest=int(row[0])
            return largest
        case "y":
            for row in table:
                if int(row[2])>largest: #only pick y coordinates
                    largest=int(row[2])
            return largest

def getPrintMatrix(matrix)->list[str]:
    """
    Creates a list of caracters to print in the right order.
    Fills gaps from the missing 2D matrix points.
    Returns a list of caracters.
    """
    xMax=biggestNum2DList(matrix,"x")
    yMax=biggestNum2DList(matrix,"y")
    printMatrix=[]

    for y in range(yMax, -1, -1):
        for x in range(0, xMax + 1):
            index = findIndex2D(matrix, str(x), str(y))

            if index == -1:
                printMatrix.append(" ")
            else:
                printMatrix.append(matrix[index][1])

        printMatrix.append("\n")

    return printMatrix

def findIndex2D(data, search1, search2):
    """
    Finds the index of the coordinate x (search1) and y (search2)
    returns the index if coordinates are found in the matrix
    returns -1 if coordinates not found
    """
    for i, e in enumerate(data):
        if (search1==e[0] and search2==e[2]):
            return i
    return -1
            
def decodePrint(url):
    """
    Takes in a url to a google doc containing a table and decodes the contents then prints it
    in the terminal.
    Returns nothing
    """
    response = requests.get(url)
    tableContent= extractHtmlContent(response)
    printMatrix=getPrintMatrix(tableContent)
    for row in printMatrix:
        print("".join(row), end="")

        

decodePrint(URL)



