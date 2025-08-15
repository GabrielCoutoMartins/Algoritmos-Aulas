import urllib3
from bs4 import  BeautifulSoup
http=urllib3.PoolManager()
pagina=http.request('GET', 'https://www.embrapa.br/')
pagina.status

sopa = BeautifulSoup(pagina.data, "lxml")
for tags in sopa(['script','style']):
	tags.decompose()

conteudo=' '.join(sopa.stripped_strings)