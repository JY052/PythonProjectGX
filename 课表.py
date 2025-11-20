import requests
from bs4 import BeautifulSoup
username="你的学号"
password="你的密码"
login_ur1="教务系统登录地址"
schedule_ur1="课程表页面地址"
session=requests.session()
login_data = {
    "username": username,
    "password": password
}
login_response = session.post(login_ur1, data=login_data)
if login_response.status_code == 200:
    print("登陆成功")
else:
    print("登陆失败")
response = session.get(schedule_ur1)
soup = BeautifulSoup(schedule_response.text, "html.parser")
tables = soup.find_all("table")
if tables:
    for row in table.find_all("tr"):
        cells = row.find_all("td")
        row_data = [cell.get_text() for cell in cells]
        print(row_data)
else:
    print("未找到")