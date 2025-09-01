from  selenium import webdriver
from selenium.webdriver.common.by import By
import time
import mysql.connector  as mysql 

conn = mysql.connect(
    user = "root",
    password = "Root@1234",
    host = "localhost",
    database='moviesData'
)
if conn.is_connected:
    print("Successfuly completed")
cursor = conn.cursor()
# create table movies(
# id int auto_increment primary key,
# title varchar(255),
# rating varchar(50),
# year year
# );

driver = webdriver.Chrome()
driver.maximize_window()
driver.get('https://www.imdb.com/chart/top/?utm_source=chatgpt.com')
all_data = driver.find_elements(By.XPATH, '//div[@class="sc-ec40e84d-1 dwYbao cli-parent li-compact"]')

count = 0 
title = driver.find_elements(By.XPATH,'//a[@class="ipc-title-link-wrapper"]//h3[@class="ipc-title__text ipc-title__text--reduced"]')[:250]
rating = driver.find_elements(By.XPATH, '//span[@class="ipc-rating-star--rating"]')
metadata_div = driver.find_elements(By.XPATH, '//div[@class="sc-15ac7568-6 fqJJPW cli-title-metadata"]')
for i , j , k in zip(title,rating,metadata_div):
    title = ' '.join(i.text.split()[1:])
    rating = j.text
    year = k.find_element(By.XPATH, './/span[1]').text
    sql = 'insert into movies(title,rating,year) values(%s,%s,%s)'
    val = (title,rating,year)
    cursor.execute(sql,val)
    conn.commit()
    print(title,rating,year)
 
cursor.close()
conn.close()  
time.sleep(3)
driver.quit()
