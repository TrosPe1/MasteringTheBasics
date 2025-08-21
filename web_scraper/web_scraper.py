from bs4 import BeautifulSoup
import requests
from urllib.parse import urljoin

#getting the lowest rating of the books we are going to look at
def rating_inp():
    while True:
        inp_lst = ["one","two","three","four","five"]
        usr_inp = input("Type the Rating you want you searched books to have('One,Two,Three,Four,Five' -> ")
        if usr_inp.lower() in inp_lst:
            inp_string = usr_inp.lower()
            inp_int = rating_converter(inp_string)
            return inp_int
        else:
            print("Type a valid rating!")
            continue


#here we converting the string(letter) rating to integer rating so we can compare easily
def rating_converter(inp_string):
        inp_lst = ["one","two","three","four","five"]
        usr_integer = 0

        if inp_string.lower() == inp_lst[0]:
            usr_integer = 1
            return usr_integer
        elif inp_string.lower() == inp_lst[1]:
            usr_integer = 2
            return usr_integer
        elif inp_string.lower() == inp_lst[2]:
            usr_integer = 3
            return usr_integer    
        elif inp_string.lower() == inp_lst[3]:
            usr_integer = 4
            return usr_integer
        elif inp_string.lower() == inp_lst[4]:
            usr_integer = 5
            return usr_integer  


#getting the max price of the books we will look at
def price_inp():
    while True:
        usr_inp = input("Type what is the maximum price of the book you are looking for! -> ")
        try:
            fl_inp = float(usr_inp)
            return fl_inp
        except:
            print("Type a valid integer!")
            continue
        

def main():

    max_price = price_inp()
    low_rating = rating_inp()

    url = "https://books.toscrape.com/index.html"

    book_titles = []

    while True:

        html_obj = requests.get(url).text

        html_soup = BeautifulSoup(html_obj, 'html.parser')

        book_lst = html_soup.find_all("li", class_="col-xs-6 col-sm-4 col-md-3 col-lg-3")

        fh = open(r"web_scraper\books.txt", "a", encoding="utf-8")

        for book in book_lst:
            #finding the price of each book
            price_obj = book.find("p", class_="price_color")
            uncleared_price = price_obj.get_text()
            price = float(uncleared_price[2:])
            

            #finding the rating of each book
            rating_obj = book.find("p")
            rating_lst = rating_obj.get("class")
            rating = rating_converter(rating_lst[1])

            if price < max_price and rating >= low_rating:
                book_title_header = book.find("h3")
                book_title_obj = book_title_header.find("a")
                title = str(book_title_obj.get("title"))
                url_ref = str(book_title_obj.get("href"))
                book_url = urljoin(url,url_ref)
                book_info = f"{title}: {book_url} \n"

                if title not in book_titles:
                    book_titles.append(title)
                    fh.write(book_info)
        
        #writting on our .txt file nd moving on to the next page logic
        pager_obj = html_soup.find("li", class_="next")
        if not pager_obj: break
        next_page_obj = pager_obj.find("a")
        next_page_href = next_page_obj.get("href")
        url = urljoin(url,next_page_href)

main()
    



