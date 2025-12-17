
import requests
from bs4 import BeautifulSoup
import  csv
from itertools import zip_longest

job_title=[]
company_name=[]
locations_name=[]
job_skill=[]
job_link=[]

result = requests.get("https://wuzzuf.net/search/jobs/?a=hpb%7Cspbg&q=python")
src = result.content

soup=BeautifulSoup(src,"lxml")

job_titles=soup.find_all("h2",{"class":"css-193uk2c"})
company_names= soup.find_all("a",{"class":"css-ipsyv7"})
locations_names=soup.find_all("span",{"class":"css-16x61xq"})
job_skills=soup.find_all("div",{"class":"css-1rhj4yg"})

for i in range(len(job_titles)):
    job_title.append(job_titles[i].text)
    company_name.append(company_names[i].text)
    locations_name.append(locations_names[i].text)
    job_skill.append(job_skills[i].text)
    job_link.append(job_titles[i].find('a').attrs["href"])

for link in job_link:
    result=requests.get(link)
    src=result.content
    soup=BeautifulSoup(src,"lxml")
    
    job_salary.append(salaries.text.strip())
    

file_list=[job_title,company_name,locations_name,job_skill,job_link]
exported=zip_longest(*file_list)
with open("D:\APL Tasks\Web scraping\data.csv","w") as my_file:
    wr=csv.writer(my_file)
    wr.writerow(["job title","company name","location","skills","Link"])
    wr.writerows(exported)
