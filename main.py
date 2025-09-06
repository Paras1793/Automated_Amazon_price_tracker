from bs4 import BeautifulSoup
import requests
from dotenv import load_dotenv
import os
import smtplib

load_dotenv()
#taking both urls_practice and live url
live_url = "https://www.amazon.com/dp/B075CYMYK6?ref_=cm_sw_r_cp_ud_ct_FM9M699VKHTT47YD50Q6&th=1"

""" What is a Header?

When making a request to Amazon or any website, your browser will send some additional
data along with the request. Typically this will be information regarding what browser
you are using, what computer you have, and what your preferred language is. This information
is included in the headers. By using the headers, Amazon's server can respond with the right
website for your region and your language.
"""

header = {
"Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.7",
    "Accept-Encoding": "gzip, deflate, br, zstd",
    "Accept-Language": "en-IN,en-GB;q=0.9,en-US;q=0.8,en;q=0.7,hi;q=0.6,gu;q=0.5",
    "Host": "httpbin.org",
    "Priority": "u=0, i",
    "Sec-Ch-Ua": "\"Chromium\";v=\"140\", \"Not=A?Brand\";v=\"24\", \"Google Chrome\";v=\"140\"",
    "Sec-Ch-Ua-Mobile": "?0",
    "Sec-Ch-Ua-Platform": "\"Windows\"",
    "Sec-Fetch-Dest": "document",
    "Sec-Fetch-Mode": "navigate",
    "Sec-Fetch-Site": "cross-site",
    "Sec-Fetch-User": "?1",
    "Upgrade-Insecure-Requests": "1",
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/140.0.0.0 Safari/537.36",
    "X-Amzn-Trace-Id": "Root=1-68bc1fb3-67db91471412d9dd6f82dd75"
}

#sending HTTP request
response = requests.get(live_url, headers=header)

soup = BeautifulSoup(response.text, "html.parser")
price = soup.find(class_="aok-offscreen").get_text()
price_without_currency = price.split("$")[1]
price_as_float = float(price_without_currency)
print(price_as_float)

#=================Send an email====================

sender_email = os.environ.get("SENDER_EMAIL_ADDRESS")
recipient_email = os.environ.get("RECIPIENT_EMAIL_ADDRESS")
email_password = os.environ.get("EMAIL_PASSWORD")
smtp_server = os.environ.get("SMTP_ADDRESS")
smtp_port = os.environ.get("SMTP_PORT")

#get the product title
product_title = soup.find(id="productTitle").get_text().strip()
print(product_title)

#set the price below which you want to get a notification
BUY_PRICE = 100
message = f"{product_title} is on sale for {price}"

if price_as_float < BUY_PRICE:
    with smtplib.SMTP(smtp_server, smtp_port) as connection:
        connection.starttls()
        connection.login(sender_email,email_password)
        connection.sendmail(sender_email,recipient_email,msg=f"Subject:Amazon price Alert!\n\n{message}\n{live_url}".encode("utf-8"))




