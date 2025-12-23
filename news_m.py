from pygooglenews import GoogleNews
def get_titles(search):
    gn = GoogleNews(country= 'IND')
    search = gn.search(search)
    newsitems = search['entries']
    for item in newsitems:
        print(item.title)
    return

get_titles(input("Enter the news topic to get World-wide Headlines : "))
