# import urllib3 as url
import requests
from bs4 import BeautifulSoup

URL= "https://docs.google.com/document/d/e/2PACX-1vTMOmshQe8YvaRXi6gEPKKlsC6UpFJSMAk4mQjLm_u1gmHdVVTaeh7nBNFBRlui0sTZ-snGwZM4DBCT/pub"


def extractHtmlContent(htmlFile)-> str:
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

def printContent(url)->None:
    table=decodeHtmlDoc(url)
    xMax = biggestNum2DList(table, 'x')
    yMax = biggestNum2DList(table, "y")
    j,i=0,0
    while j <= yMax:
        
        while True:
            for row in table:
                if int(row[0])==i and int(row[2])==j:
                    print(row[1],end="")
                    if i==0: # there is no (1,0)
                        j+=1
                        i+=1
                elif i>=xMax:
                    i=0
                    print("\n")
                    j+=1
                    break
        
        
        

printContent(URL)



