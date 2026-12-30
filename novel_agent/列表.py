import chardet
import hmac
import hashlib
import base64
import threading  #多线程
import requests
import re
import datetime  #时间戳
import time #时间
import urllib.parse   # url编码
import json
import random  #随机
import xlrd  #表格
from bs4 import BeautifulSoup
import sys
import pandas as pd
from lxml import etree
import webbrowser
import os
import numpy as np
from urllib.parse import quote

import html

#with open("整体/2车辆/其他/记录/德立云/京津冀.txt", 'r', encoding='utf-8') as file:
    #德立云列表 = [line.strip().split() for line in file]
#with open("整体/2车辆/其他/记录/p云/京津冀.txt", 'r', encoding='utf-8') as file:
    #p云列表 = [line.strip().split() for line in file]
时分秒 = lambda s: f"{s//86400}天{(s%86400)//3600:02}时{(s%3600)//60:02}分{s%60:02}秒" if s//86400 else f"{(s%86400)//3600:02}时{(s%3600)//60:02}分{s%60:02}秒"
时分 = lambda s: f"{s//1440}天{(s%1440)//60:02}时{(s%60):02}分" if s//1440 else f"{(s%1440)//60:02}时{(s%60):02}分"

版本 = "1.07"
密码 = input(f"\033[1;34m当前版本：{版本}\n请输入密码：  ")
uatxt = "整体/ua微信头.csv"#微信ua头
with open(uatxt, "r", encoding="utf-8") as uatou:
    uatou = uatou.readlines()
###---------------------------------------------###
url_检查版本 = f"https://share.weiyun.com/5Yqti2hD"
headers_检查版本 = {
    "Host":"share.weiyun.com",
    "Sec-Fetch-Site":"none",
    "Connection":"keep-alive",
    "Sec-Fetch-Mode":"navigate",
    "Accept":"text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
    "User-Agent":uatou[random.randrange(0,585)].strip(),
    "Accept-Language":"zh-CN,zh-Hans;q=0.9",
    "Sec-Fetch-Dest":"document",
    "Accept-Encoding":"gzip, deflate, br"
}
try:
    #r = requests.post(url=url_检查版本, headers=headers_检查版本, json=data_检查版本)
    r = requests.get(url=url_检查版本, headers=headers_检查版本)
    r.raise_for_status()
except:
    sys.exit(f"服务器异常,请重新连接。。。")
else:
    r = r.text
    cbb = re.findall('(?<=cbb\":\").*?(?=\")',r)
    cks = re.findall('(?<=cks\":\").*?(?=\")',r)
    cbb = cbb[0] if cbb != [] else "未知"
    cks = cks[0] if cks != [] else "未知"
    if cbb == 版本:
        print(f"当前为最新版本： \n开始验证密码......")
        time.sleep(1)
        if cks == 密码:
            print("密码效验成功✅,开始执行")
        else:
            sys.exit("密码错误❌，请重新连接。。。。")
    else:
        sys.exit(f"服务器需要更新：最新版本{cbb}\n你当前版本：{版本}")
###---------------------------------------------###
省份 = "新宁青甘陕藏云贵川渝琼桂湘鄂豫鲁赣闽皖浙苏黑吉辽蒙晋冀津粤沪京"
lbtxt = "liebiao.txt"#总列表文档
rz0 = "整体/2车辆/其他/记录/0rz.txt"      #总储存对比文档
rz100 = "整体/2车辆/100rz.txt"  #总日志
TZrz0 = "0TZrz.txt"  #总开关
rzjl = "整体/2车辆/其他/记录/0jlrz.json"    #总记录日志
if os.path.isfile(rz100):
    os.remove(rz100)#起步先删除文件(日志文件)
if os.path.isfile(TZrz0):
    os.remove(TZrz0)#起步先删除文件(开关文件)
###---------------------------------------------###
print("=" * 37 + "\n文件:"+lbtxt+"\n"+"=" * 37)
列表车牌 = []
with open(lbtxt, "r", encoding="utf-8") as file:
    for line in file:
        line = line.strip().replace(' ','').upper().replace('I', '1').replace('O', '0')#去除多余前后+中间空格+小写变大写
        if 7 <= len(line) <= 9 and line[0] in 省份:
            列表车牌.append(line)
    print("本次一共有" + str(len(列表车牌)) + "个数据")
###---------------------------------------------###
xhzs = 1
qkxc0 = input("是否开启10秒清空日志:\n(留空是/任意否):\n")

xhjg1 = 0  #设置停留总分钟数
print("=" * 37+"\n ╔═════════════════════════════════╗\n ║        🌐开始执行🌐        ║\n ║                                 ║\n    总共循环需要♻️:    " + str(xhzs) + "次    \n    单次循环等待♻️:    " + str(xhjg1) + "分钟    \n ╚═════════════════════════════════╝\n"+"=" * 37)
###---------------------------------------------###

# 起步 清空文件每30秒清空一次
with open(rz100, "a", encoding="utf-8") as file:
    file.write('开始')
#检测有没有此文件,没有则创建一个
with open(rz0, "a", encoding="utf-8") as file:
    file.write("")
#开关控制每次运行前自动清空
with open(TZrz0, "a", encoding="utf-8") as file:
    file.write("\n开始")
jtcids = 11 #捷停车id总数
ydtids = 50 #一点停查询50个检测是否一次更新
ydtyzid = "847057"#一点停椰子
ymhlids = 3 #云盟互联id总数
###---------------------------------------------###
bsytoken = "oInGQwecpp29tnCWHnTqPmFHhTHs"
###     泊时易    #####
zbytcyzm = "03b358af6ddd4f029be194e90d09cb71"#(19931890783)
###   中北驿停车    ####
zyhstcyzm = "eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJvcGVuaWQiOiJvcTdjSzAyR3pTSDVock40Z2dydzFuZk1OTjI4Iiwid3BDb2RlIjoiMDAxMDAwMDcifQ.mFuJbitNExJyrQiJu7mKNheS2fLRfnVQDEmMZW7C62M"
######  北京中怡和胜验证码
gatcyzm = "SERVERID=23352203a045a7d9cfa794ec393d2399|1724259875|1724259851; ASP.NET_SessionId=14wndbfyoqlf3pvhnrolpm0i; SmartSystem_WeiXinOpenId=oTaQR1F4dxYl6MxfQDvKKoEDKbic; SmartSystem_WeiXinUser_Request_CompnayId=1655455909491605506"
###  北京国安停车验证码 
cytcyzm = "eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJvcGVuaWQiOiJvcTdjSzAyR3pTSDVock40Z2dydzFuZk1OTjI4Iiwid3BDb2RlIjoiMDAxMDAwMDMifQ.V52_TbxldILjjV93D4SCkWFvCKcrBL6r-Xjm0PQ1eLI"
####    北京朝阳停车验证码
优约行验证码 = "eyJhbGciOiJIUzI1NiJ9.eyJzdWIiOiJiYWNrZW5kIiwib3BlbmlkIjoib3lBZGQ1YU1vODg3RUhHU2Q5MGlsR2Y1dVVjNCIsImlzcyI6ImN5YW4iLCJpYXQiOjE3NDQzMDgyMDUsImp0aSI6Im95QWRkNWFNbzg4N0VIR1NkOTBpbEdmNXVVYzQifQ.T_YiJkPGgbnQXu_ln3UX6_G6_vDjEwvp1cs01MOuFlM"
        
###---------------------------------------------###
lftcyzm = "84_Y-9zbILPZEJbOLcNKQLIgv4EJCW5IfHKvp9A-TMxrMHIP_hucb-jvEy5xwUtwdfytMWckwyfqFbnCDG2-1USjbBKA_JAs7ajIHQch-COF2U"
###廊坊##
###---------------------------------------------###
tjjt = "eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJhdWQiOiI3MzEyNjEyOTE3Njc1MDA4In0.FNmj6U32yu5apLeQhn25PjXQqGfudL-saHWE1JzdoPg"
#####♂♂  天津津亭token  ♀♀#######
tjzxid = "40ed2bc518602c24253cc1bf5006ff7e"
###天津智享
###---------------------------------------------###
leliuyzm = "JSESSIONID=D6D84ABCA0EA085EC39AB1A76395C05F; UID=9d4b042ea35648a490784dfd1a9b7ae2"
####    广东勒流智泊    ######
jyrcyzm = "586fc9e3e6387bf6c3fa7cd17edb6be2"
######   广东揭阳榕城泊车 验证码
zjzhtcyzm = "eyJucyI6IjBGRjAxQTJBNEZGSDE3WlUyT0FXNkg1U0hHUU5BVU5KIiwidHMiOjE3MjQzMjQxMDAwMDAsImRyaXZlckRlYWxlcklkIjoxMDMsIm9wZW5pZCI6Im8yNm12NnBPcHhCTXVhNENPVmRqcTVOZUZaTk0iLCJidXlpZCI6IiIsImF1dGhNb2RlbCI6MX0="
###   广东湛江智慧停车验证码
gxyyzm = "eyJucyI6IkpWWkI3OFJaSktBSVVWQTU0Qk9USUQxQTZaMUlZTlpMIiwidHMiOjE3MjQzMDAxNTEwMDAsImRyaXZlckRlYWxlcklkIjowLCJvcGVuaWQiOiJvWHllWTBiX3RsMHhZX0N2ZUtOQS1tRzlzQ3dJIiwiYnV5aWQiOiIiLCJhdXRoTW9kZWwiOjF9"
######## 广东管信云验证
gdsgwengyuanyzm = "eyJ0cyI6MTcyNjgxNjU0OTkyNywibnMiOiI4dDQ2N01HcnRKYWNXa0E0UUp6ZU53cEptR3pLbmRuNXlEM2giLCJkcml2ZXJEZWFsZXJJZCI6MTEwLCJvcGVuSWQiOiJvNXNJZTVjVDFjb1dheDV3R21DX3ItT2VsS0lvIiwiYXV0aE1vZGVsIjoxfQ=="
######      广东韶关翁源       ######
szztcyzm = "706a69367236734c4a3952634a6558484a336f655948596e6d423874"
######       广东深圳纵停车      ######
rongguitcyzm = "eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJkIjoie1wicGxhdGZvcm1UeXBlXCI6NCxcInBsYXRmb3JtSWRcIjpcIm93MnhONF9xbkM4RUNsWFJvR255eHBkYnVSUzRcIixcInBsYXRmb3JtSWQyXCI6XCJvV0dGWnhPMG5CRHhERHdGTV9DbnlycEw2Nm84XCIsXCJhdmF0YXJcIjpcIlwiLFwidXNlclR5cGVcIjoyLFwidXNlcklkXCI6MCxcImF1dGhUaW1lXCI6MTcyNjk4Njc0ODk5NCxcImV4cGlyZVRpbWVcIjoxNzQyNTM4NzQ4OTk0fSJ9.G_ZsBrp7Hm-SoIFRpFt4iJHa3CywxkfTyjbX8CMsXng"
######     广东容桂停车        ######
huzhuyzm = "cfe6b251-50a6-41c3-976c-8cd206812d2c"
######    广东互助         ######
###---------------------------------------------###
zztcyzm = "eyJucyI6IlJMT1A1OEtQREZETko0Uk9WT1c1WDdZSFFCWks1ODNIIiwidHMiOjE3MjY3NjA5NjMwMDAsImRyaXZlckRlYWxlcklkIjowLCJvcGVuaWQiOiJvTjBiX3dxWjZMOHFMTWt6ci15ZkNsUEZ4bThBIiwiYnV5aWQiOiIiLCJhdXRoTW9kZWwiOjF9"
######      株洲停车       ######
###---------------------------------------------###
anhuiaqyzm = "85e78d7f43d871819a0252208a6b526f"
##安徽安庆验证码
###---------------------------------------------###
gcetcyzm = "osBqp6aB-iWjY2DAru7WO7jw9fKs"
###港城e停车
jsczjiangdongyzm = "eyJub25jZV9zdHIiOiJKa0NicDIiLCJ0aW1lc3RhbXAiOiIyMDI0LTA5LTIwIDE0OjQ3OjQ2IiwiYXBwSUQiOiJ3eDliNTFkMjZhM2MwY2QwNzAiLCJzaWduIjoiNzkyOGFkMzMwMzliNWY2OWQ4NDFkZmQwNmYzMDkyMDIifQ%3D%3D"
######      江苏常州江东停车       ######
rytyzm = "c59fe9d902446ac66237c1479cbbfba1"
######      江苏南通如意停       ######
江苏无锡验证码 = ".eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJzdWIiOiJcIjE4MDcwOTcyNTU3NjE1NjM2NDlcIiIsImV4cCI6MTczNjI2NDQ1NX0.Kc3g8xqCXwuXYAKMMxjvj-evV0ruPZfzLbTvlu6kz2M"
###    江苏无锡停车  ###
###---------------------------------------------###
zhangzhoutcyzm = "eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJleHAiOjE3MzA0NjQxNTksInVzZXJuYW1lIjoib0lnSXU1ZFZuemhhTmY2d2l0VUZMUXhDY1BtMCJ9.us6ABrfG_J74qJhDQEUSjx81pLqOE2tSQ9mNjbY2voE"#####      福建漳州智慧       ######
#福建漳州
###---------------------------------------------###
#浙江
renyitcyzm = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJleHAiOjEwMzY2ODA0MDk5LCJpZCI6NjU1OTAyMX0.C-x_PrN15rRL8kE8vudrdS6OGgNorthq9che-QyKFVo"
######    任意停车         ######
xiqueytcyzm = "0af2d446-f430-4030-b441-66ebe146a435"
######     喜鹊云停车        ######
wzzhyzm = "eyJucyI6IkZHU0hQOVcxUTRMWFdHOFo5QTNKVDZCQlo5N1BIQThVIiwidHMiOjE3MjY3MzE3MDAwMDAsImRyaXZlckRlYWxlcklkIjoxMDMsIm9wZW5pZCI6Im9ReGRRNkZoLUxfcFpnR1lpZVo1TWRPQkxjWEUiLCJidXlpZCI6IiIsImF1dGhNb2RlbCI6MX0="
######     温州智慧城市        ######
瑞祥验证码 = "JSESSIONID=CBE40F78B6DA1998D0E051EF67957890"
###---------------------------------------------###
#东北
lnsyyzm = "token f1c64722589c8b77a7e0b9a4487fb897"
#辽宁沈阳 本溪
###---------------------------------------------###
hqtyzm = "eyJhbGciOiJIUzUxMiJ9.eyJjdXJyZW50X3VuaW9uaWQiOiJvanpteXMyRHl4Q3BnT0lVQTBfaFk1bnJla3BJIiwiY3VzdG9tZXJfbmlja25hbWUiOiIiLCJhcHBfdXNlcmlkIjoiIiwiY3VzdG9tZXJfcGhvbmUiOiIiLCJoNV9vcGVuSWQiOiIiLCJ1c2VyX2tleSI6IjAxMzBlZjMxLTkxYTAtMzM1Yi1hNGQ1LTk0NjM1Nzk3ZjM4MyIsImN1c3RvbWVyX25hbWUiOiIiLCJjdXN0b21lcl9pZCI6IjU1NTMwMjUiLCJjdXJyZW50X29wZW5JZCI6Im9jNTBiNDlIcktQZkZtMlozYkk3OWZyWTU1R1kifQ.MpdRtlfjSuRX3SHttAvwOVwDHEygY3AYU066k0wHBn-eHmqDutTAjIBHBltqiLjxpABWjfLhiL8hZwolEBP91Q"
########红轻停  #####
zwtcyzm = "2ebc7739417d4c64a3118ae9c4ac6d49"
###   知位停车   #####
印象星验证码 = "eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJ1bmlvbklkIjoib1FaX0UxV2Q3T0V3aGYzNnRLb0dJRUdJOVU3VSIsInBob25lTnVtYmVyIjoiMTU2OTU1MTg0MjAiLCJzZXNzaW9uS2V5IjoiSlNQaFMzdGwwblZJcEdqbmRXWHF2UT09Iiwib3BlbklkIjoib1NlcHI1VnFMeVNXSVlLeHRkZ1hEXzJaS2pmdyIsImV4cCI6MTc0Mzg0NDYxMywiaWF0IjoxNzQzNzU4MjEzLCJtZW1iZXJJZCI6IjE4NjgxOTQ2NzAwMjAzNTgxNDUifQ.O-2av3H5FQ3Dw24u4I6aY8Wu82ejU3NkQcjM1WiVN3Y"
        
###---------------------------------------------###
云南昆明云智验证码 = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJuYmYiOjE3NDU4MTA2MzYsImRhdGEiOiJ7XCJjZXJ0aWZpY2F0aW9uXCI6MCxcImlkXCI6MTMyNzQ1NjQyMDQ5MjI0Mjk0NCxcInBob25lTnVtYmVyXCI6XCLlvq7kv6HnlKjmiLcxMzI3NDU2NDIwNDkyMjQyOTQ0XCIsXCJ1c2VySWRcIjpcIjEzMjc0NTY0MjA0OTIyNDI5NDRcIn0iLCJleHAiOjE3NDkwODMwMzYsImlhdCI6MTc0NTgxMDYzNn0.26iNF06AfYmr0UTMwhun9NsQncZg2gdxaI5OiqdVqA0"
###---------------------------------------------###
    
def 发送问题(text):
    timestamp = (int(time.mktime(time.localtime(time.time())))) * 1000
    secret = 'SEC8d86fdd5a7f31d6909ff5d62d5c7c63ca16762aa52bd889eeb3d5933c9f73076'
    secret_enc = secret.encode('utf-8')
    string_to_sign = '{}\n{}'.format(timestamp, secret)
    string_to_sign_enc = string_to_sign.encode('utf-8')
    hmac_code = hmac.new(secret_enc, string_to_sign_enc, digestmod=hashlib.sha256).digest()
    sign = urllib.parse.quote_plus(base64.b64encode(hmac_code))
    url = f"https://oapi.dingtalk.com/robot/send?access_token=0bb26758a9b1f5a0ce97c5cca5b1a8806d02a382600a7abd99c05b18819e1080&timestamp={timestamp}&sign={sign}"
    json = {"text":{"content":text},"msgtype":"text"}
    fs = requests.post(url=url,json=json)
    fs = re.findall('(?<=errmsg\":\").*?(?=\")',fs.text)
    fs = fs[0] if fs != [] else "失败"
    if fs == "ok":
        #print("❌错误问题🌐发送成功"✅)
        return f"❌错误问题🌐发送成功✅\n{text}"
    else:
        return f"❌错误问题发送失败❌\n{text}"
        
def 发送检测(text,rz_yz):
    """检测是✅否❌存在"""
    with open(rz0, "r", encoding="utf-8") as file:
        str = file.read()
    rz_yz = rz_yz.replace('*','')
    rz_yz1 = re.findall(f'(?<={rz_yz}).*?(?=了已经)',str)
    if rz_yz1 == []:
        """发送✅"""
        with open(rz0, "a", encoding="utf-8") as file:
            file.write(rz_yz + "存在了已经\n")
        with open(rzjl, "a", encoding="utf-8") as file:
            file.write(f"{text}\n")
        print(rz_yz,"\n✅==内容已添加到日志✅\n")
        timestamp = (int(time.mktime(time.localtime(time.time())))) * 1000
        secret = 'SEC8d86fdd5a7f31d6909ff5d62d5c7c63ca16762aa52bd889eeb3d5933c9f73076'
        secret_enc = secret.encode('utf-8')
        string_to_sign = '{}\n{}'.format(timestamp, secret)
        string_to_sign_enc = string_to_sign.encode('utf-8')
        hmac_code = hmac.new(secret_enc, string_to_sign_enc, digestmod=hashlib.sha256).digest()
        sign = urllib.parse.quote_plus(base64.b64encode(hmac_code))
        url = f"https://oapi.dingtalk.com/robot/send?access_token=0bb26758a9b1f5a0ce97c5cca5b1a8806d02a382600a7abd99c05b18819e1080&timestamp={timestamp}&sign={sign}"
        json = {"text":{"content":text},"msgtype":"text"}
        fs = requests.post(url=url,json=json)
        fs = re.findall('(?<=errmsg\":\").*?(?=\")',fs.text)
        fs = fs[0] if fs != [] else "失败"
        if fs == "ok":
            #print("1️⃣号机器人🤖发送成功✅")
            return "1️⃣号机器人🤖发送成功✅"
        else:
            """2️⃣号"""
            timestamp = (int(time.mktime(time.localtime(time.time())))) * 1000
            secret = 'SECde4ee19c5c6acb929bb12ad281315bbccb15f7822d4a4f02d81eb279f73abca9'
            secret_enc = secret.encode('utf-8')
            string_to_sign = '{}\n{}'.format(timestamp, secret)
            string_to_sign_enc = string_to_sign.encode('utf-8')
            hmac_code = hmac.new(secret_enc, string_to_sign_enc, digestmod=hashlib.sha256).digest()
            sign = urllib.parse.quote_plus(base64.b64encode(hmac_code))
            url = f"https://oapi.dingtalk.com/robot/send?access_token=d26a4e461867f410450e2e85e3aa2307fa52c7bcb8dc026562f93cd24fbef791&timestamp={timestamp}&sign={sign}"
            json = {"text":{"content":text},"msgtype":"text"}
            fs = requests.post(url=url,json=json)
            fs = re.findall('(?<=errmsg\":\").*?(?=\")',fs.text)
            fs = fs[0] if fs != [] else "失败"
            if fs == "ok":
                #print("2️⃣号机器人🤖发送成功✅")
                return "2️⃣号机器人🤖发送成功✅"
            else:
                """3️⃣号"""
                timestamp = (int(time.mktime(time.localtime(time.time())))) * 1000
                secret = 'SEC183881511b21b590a9f814704d189256f266da28b1139a629bf79b589ea1c8a7'
                secret_enc = secret.encode('utf-8')
                string_to_sign = '{}\n{}'.format(timestamp, secret)
                string_to_sign_enc = string_to_sign.encode('utf-8')
                hmac_code = hmac.new(secret_enc, string_to_sign_enc, digestmod=hashlib.sha256).digest()
                sign = urllib.parse.quote_plus(base64.b64encode(hmac_code))
                url = f"https://oapi.dingtalk.com/robot/send?access_token=58a1d49e99455aa671b78901f4916c42b7b0551d8bfa3a8e47d96a8a49b085ff&timestamp={timestamp}&sign={sign}"
                json = {"text":{"content":text},"msgtype":"text"}
                fs = requests.post(url=url,json=json)
                fs = re.findall('(?<=errmsg\":\").*?(?=\")',fs.text)
                fs = fs[0] if fs != [] else "失败"
                if fs == "ok":
                    #print("3️⃣号机器人🤖发送成功✅")
                    return "3️⃣号机器人🤖发送成功✅"
                else:
                    """4️⃣号"""
                    timestamp = (int(time.mktime(time.localtime(time.time())))) * 1000
                    secret = 'SEC76752482ba944e87bbb0868748b1deca4fac267b04d0b7c00f4aafd595229517'
                    secret_enc = secret.encode('utf-8')
                    string_to_sign = '{}\n{}'.format(timestamp, secret)
                    string_to_sign_enc = string_to_sign.encode('utf-8')
                    hmac_code = hmac.new(secret_enc, string_to_sign_enc, digestmod=hashlib.sha256).digest()
                    sign = urllib.parse.quote_plus(base64.b64encode(hmac_code))
                    url = f"https://oapi.dingtalk.com/robot/send?access_token=d7c144ce60b954ad3526029bdd87b8edae93ae2c6413b6346a99e546ebc06f47&timestamp={timestamp}&sign={sign}"
                    json = {"text":{"content":text},"msgtype":"text"}
                    fs = requests.post(url=url,json=json)
                    fs = re.findall('(?<=errmsg\":\").*?(?=\")',fs.text)
                    fs = fs[0] if fs != [] else "失败"
                    if fs == "ok":
                        #print("4️⃣号机器人🤖发送成功✅")
                        return "4️⃣号机器人🤖发送成功✅"
                    else:
                        timestamp = (int(time.mktime(time.localtime(time.time())))) * 1000
                        secret = 'SECf57140e09765659932d14b601ef76a7b79db760a1fb6c556b048cdbaea5f4f03'
                        secret_enc = secret.encode('utf-8')
                        string_to_sign = '{}\n{}'.format(timestamp, secret)
                        string_to_sign_enc = string_to_sign.encode('utf-8')
                        hmac_code = hmac.new(secret_enc, string_to_sign_enc, digestmod=hashlib.sha256).digest()
                        sign = urllib.parse.quote_plus(base64.b64encode(hmac_code))
                        url = f"https://oapi.dingtalk.com/robot/send?access_token=1c9af25da8ad8f89e092be519956fc71dc1b496c2bcc3b9c6d6dbb2b19db9412&timestamp={timestamp}&sign={sign}"
                        json = {"text":{"content":text},"msgtype":"text"}
                        fs = requests.post(url=url,json=json)
                        fs = re.findall('(?<=errmsg\":\").*?(?=\")',fs.text)
                        fs = fs[0] if fs != [] else "失败"
                        if fs == "ok":
                            #print("5️⃣号机器人🤖发送成功✅")
                            return "5️⃣号机器人🤖发送成功✅"
                        else:
                            fs = requests.get(f"https://push.showdoc.com.cn/server/api/push/7117855854cd38802d7e982f413aed2c427370768?title={rz_yz}&content={text}")
                            return "备用微信机器人🤖发送成功✅"
    else:
        """不发送❌"""
        print(rz_yz,"\n❌内容已经存在===不会重复发送❌\n")


def xc0():
  xhcs = 0   #循环次数
  xhjg = xhjg1 * 60#设置分钟数
  for i in range(xhzs * 3):  #循环次数设置
    xhcs = xhcs + 1
    for chepai in 列表车牌:
        chepai1 = urllib.parse.quote(chepai)
        ######     清空文件       ######
        time.sleep(20)#等待10秒,清空一次
                
        with open(rz100, "w", encoding="utf-8") as file:
            file.write('开始')
        
def xc1():
  
  xhcs = 0   #循环次数
  xhjg = xhjg1 * 60#设置分钟数
  for i in range(xhzs):  #循环次数设置
    xhcs = xhcs + 1
    for chepai in 列表车牌:
        chepai1 = urllib.parse.quote(chepai)
        #a=random.randrange(1,3)
        #time.sleep(a)#强制等待
        with open(TZrz0, "r", encoding="utf-8") as tzrz:
            tzrz = tzrz.readlines()[-1].strip()
            if tzrz == "停止":
                sys.exit()#停止运行
            while tzrz == "暂停":
                time.sleep(60)
                with open(TZrz0, "r", encoding="utf-8") as tzrz:
                    tzrz = tzrz.readlines()[-1].strip()
        sj = (int(time.mktime(time.localtime(time.time()))))
        sj13=random.randrange(100,333)
        sj = f"{sj}{sj13}"  #13位时间戳
        #print("时间戳====",sj)
###         保定驿停车           #####        
        ptmc = "001"
        url_baodingytc = f"https://bdmanager.scsonic.cn/parking-baoding-api/api/coupons/user/oINVt5ciro7c-cmg2suz1z-llK2I"
        try:
            r1 = requests.get(url=url_baodingytc)
            r1.raise_for_status()
        except:
            pass
        else:
          r12 = r1.text
          #print(r12)
        url_baodingytc2 = f"https://bdmanager.scsonic.cn/parking-baoding-api/api/car/license/getCarByCid?cid=95d9017098174d18aa86318a1aa1f6e9"
        try:
            r2 = requests.get(url=url_baodingytc2)
            r2.raise_for_status()
        except:
            pass
        else:
            r22 = r2.text
            #print(r22)
        url_baodingytc3 = f"https://bdmanager.scsonic.cn/parking-baoding-api/api/parkOrder/park/list"
        headers_baodingytc3 = {
            "content-type":"application/json;charset=UTF-8",          
            "User-Agent":"Mozilla/5.0 (iPhone; CPU iPhone OS 17_3 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Mobile/15E148 MicroMessenger/8.0.47(0x18002f28) NetType/WIFI Language/zh_CN"
        }
        json_baodingytc3 = {
            "plate_no":chepai,
            "page_size":20,"page_no":1
        }
        try:
            r3 = requests.post(url=url_baodingytc3, headers=headers_baodingytc3, json=json_baodingytc3)
            r3.raise_for_status()
        except:
            pass
        else:
            r32 = r3.text
            #print(r32)
            h1 = (re.findall(r"(?<=h1>).*?(?=\.)", r32))
            if h1== []:
                print
            else:
                h1 = h1[0]
                print("保定驿停车超时了An error occurred")
            dz = (re.findall(r"(?<=park_name\":\").*?(?=\")", r32))
            if dz == []:
                with open(rz100, "a", encoding="utf-8") as file:
                    file.write(f"保定驿停车-车牌：{chepai}=={r32}\n")
            else:
                dz = dz[0]
                sj = (re.findall(r"(?<=in_time\":\").*?(?=\")", r32))
                if sj == []:
                    sj ="时间未知"
                else:
                    sj = sj[0]
                lc = (re.findall(r"(?<=out_time\":\").*?(?=\")", r32))
                if lc == []:
                    print
                else:
                    lc = lc[0]
                text = f"平台：{ptmc}\n车牌：{chepai}\n地址：保定市{dz}\n进入：{sj}\n离场：{lc}\n\n"
                print(text)
                检测结果 = 发送检测(text, f"{ptmc}  {chepai}  {sj}")
                if 检测结果:
                    print(检测结果)
                
        ptmc = "001-1临时"
        url_baodingytc4 = f"https://bdmanager.scsonic.cn/parking-baoding-api/api/trans/park/arrears"
        headers_baodingytc4 = {
            "content-type":"application/json;charset=UTF-8",          
            "User-Agent":"Mozilla/5.0 (iPhone; CPU iPhone OS 17_3 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Mobile/15E148 MicroMessenger/8.0.47(0x18002f28) NetType/WIFI Language/zh_CN"
        }
        json_baodingytc4 = {
            "plate_no":chepai,
            "page_size":20,"page_no":1
        }
        try:
            r4 = requests.post(url=url_baodingytc4, headers=headers_baodingytc4, json=json_baodingytc4)
            r4.raise_for_status()
        except:
            pass
        else:
          r42 = r4.text
          #print(r42)
          h1 = (re.findall(r"(?<=h1>).*?(?=\.)", r42))
          if h1== []:
              print
          else:
              h1 = h1[0]
              print("保定临时超时了An error occurred")
          dz = (re.findall(r"(?<=park_name\":\").*?(?=\")", r42))
          if dz == []:
              with open(rz100, "a", encoding="utf-8") as file:
                  file.write(f"保定临时-车牌：{chepai}=={r42}\n\n")
          else:
            dz = dz[0]
            sj = (re.findall(r"(?<=in_time\":\").*?(?=\")", r42))
            if sj == []:
                sj ="时间未知"
            else:
                sj = sj[0]
            lc = (re.findall(r"(?<=out_time\":\").*?(?=\")", r42))
            if lc == []:
                print
            else:
                lc = lc[0]
            zp = (re.findall(r"(?<=image_url\":\").*?(?=\")", r42))
            if zp == []:
                print
            else:
                zp = zp[0]
            text = f"平台：{ptmc}\n车牌：{chepai}\n地址：{dz}\n进入：{sj}\n离场：{lc}\n照片：{zp}\n\n"
            print(text)
            检测结果 = 发送检测(text, f"{ptmc}  {chepai}  {sj}")
            if 检测结果:
                print(检测结果)
            
    print(f"1保定驿停车第{xhcs}遍运行结束,等待{xhjg}秒继续")
    time.sleep(xhjg)
  print("第1 保定驿停车结束")

def xc2():
##############################
  jtchs = 0  #捷停车ID起步点数
##############################
  xhcs = 0   #循环次数
  xhjg = xhjg1 * 60#设置分钟数
  for i in range(xhzs):  #循环次数设置
    xhcs = xhcs + 1
    for chepai in 列表车牌:
        chepai1 = urllib.parse.quote(chepai)
        a=random.randrange(1,3)
        time.sleep(a)#强制等待
        with open(TZrz0, "r", encoding="utf-8") as tzrz:
            tzrz = tzrz.readlines()[-1].strip()
            if tzrz == "停止":
                sys.exit()#停止运行
            while tzrz == "暂停":
                time.sleep(60)
                with open(TZrz0, "r", encoding="utf-8") as tzrz:
                    tzrz = tzrz.readlines()[-1].strip()
        a=random.randrange(5,10)
        #print(f"等待{a}秒")
        time.sleep(a) #等待随机5-10秒一个
        #####车牌编码chepai1######
        chepai1 = urllib.parse.quote(chepai)
        sj = (int(time.mktime(time.localtime(time.time()))))
        sj13=random.randrange(100,333)
        sj = f"{sj}{sj13}"  #13位时间戳
        #print("时间戳====",sj)
#####         捷停车           #####    
        ptmc = "002"
        chepai2=chepai[0]
        chepai3=chepai[1:]
        chepai=f"{chepai2}-{chepai3}"
        if jtchs == jtcids:
          jtchs = 0 #验证码行数恢复初始值
        yzm = [
          {"privacyOption":1,"sign":"EAE82B79CCC871EEA2D38BAC4B85EA42","timestamp":sj,"nonce":"F2AC203E-B489-4463-A6F4-15691A78B18B","longitude":"0.000000","applictionVersion":"60206","latitude":"0.000000","isNewReport":1,"orderVersion":"2.2","userId":"78226a34c1954b0f949235e6f50886fc","token":"eyJhbGciOiJIUzI1NiJ9.eyJqdGkiOiI3ODIyNmEzNGMxOTU0YjBmOTQ5MjM1ZTZmNTA4ODZmYyIsInN1YiI6IntcInVzZXJTb3VyY2VcIjpcIkFQUFwiLFwib3NUeXBlXCI6XCJpT1NcIixcImRldmljZUlkXCI6XCI2MzlGOTk3Qi1GNUNGLTQ4NzAtOTdEMC04ODg2MUNBNjBGQTJcIn0iLCJpYXQiOjE3MTkyMDgzNzAsImV4cCI6MTcyMTgwMDM3MH0.1ugV9OYO-NJPgb_Ao88h28gc7albgOCZFIB4DZQ4qaA","applictionType":"APP","signType":"MD5","carNo":chepai},
          {"privacyOption":1,"sign":"A2F0DE90F76247CF08AAD0027250598A","timestamp":sj,"nonce":"46E2EB56-8C37-4411-B65B-81AEEDFAF82A","longitude":"0.000000","applictionVersion":"60206","latitude":"0.000000","isNewReport":1,"orderVersion":"2.2","userId":"c58ced46a68d45b78ad49636ade18ee1","token":"eyJhbGciOiJIUzI1NiJ9.eyJqdGkiOiJjNThjZWQ0NmE2OGQ0NWI3OGFkNDk2MzZhZGUxOGVlMSIsInN1YiI6IntcInVzZXJTb3VyY2VcIjpcIkFQUFwiLFwib3NUeXBlXCI6XCJpT1NcIixcImRldmljZUlkXCI6XCI2MzlGOTk3Qi1GNUNGLTQ4NzAtOTdEMC04ODg2MUNBNjBGQTJcIn0iLCJpYXQiOjE3MTkyNDM0NzEsImV4cCI6MTcyMTgzNTQ3MX0.TGHICcduouHdC8oJF4LLl2EQuBtdZuhxzwPnPYpLrhw","applictionType":"APP","signType":"MD5","carNo":chepai},
          {"privacyOption":1,"sign":"0BEA50E247D6CEF5AC8E8370FF5F9955","timestamp":sj,"nonce":"F5172A9E-6901-4A01-8F8E-E21591129D63","longitude":"0.000000","applictionVersion":"60206","latitude":"0.000000","isNewReport":1,"orderVersion":"2.2","userId":"e5ab48d1e5334808a896ca9820fba285","token":"eyJhbGciOiJIUzI1NiJ9.eyJqdGkiOiJlNWFiNDhkMWU1MzM0ODA4YTg5NmNhOTgyMGZiYTI4NSIsInN1YiI6IntcInVzZXJTb3VyY2VcIjpcIkFQUFwiLFwib3NUeXBlXCI6XCJpT1NcIixcImRldmljZUlkXCI6XCI2MzlGOTk3Qi1GNUNGLTQ4NzAtOTdEMC04ODg2MUNBNjBGQTJcIn0iLCJpYXQiOjE3MTkyNDQwNDEsImV4cCI6MTcyMTgzNjA0MX0.0qho1AuRDZxURMRxDqqlekCfAawK1qd4FuS-keM_lhg","applictionType":"APP","signType":"MD5","carNo":chepai},
          {"privacyOption":1,"sign":"558FDD10A953E9218C4C4AF81F4EA6FA","timestamp":sj,"nonce":"C46DA67E-C46C-4641-B023-8A955A497EEF","longitude":"0.000000","applictionVersion":"60206","latitude":"0.000000","isNewReport":1,"orderVersion":"2.2","userId":"37bcd464391b4f4d9e699a062b40d93a","token":"eyJhbGciOiJIUzI1NiJ9.eyJqdGkiOiIzN2JjZDQ2NDM5MWI0ZjRkOWU2OTlhMDYyYjQwZDkzYSIsInN1YiI6IntcInVzZXJTb3VyY2VcIjpcIkFQUFwiLFwib3NUeXBlXCI6XCJpT1NcIixcImRldmljZUlkXCI6XCI2MzlGOTk3Qi1GNUNGLTQ4NzAtOTdEMC04ODg2MUNBNjBGQTJcIn0iLCJpYXQiOjE3MTkyNDQyMDgsImV4cCI6MTcyMTgzNjIwOH0.7i0ZlBxPjFbhzWDJyeQVQQwvkzLxCa-5RpYWJ0C3_0E","applictionType":"APP","signType":"MD5","carNo":chepai},
          {"privacyOption":1,"sign":"EC30333AF8A337B4EB1BE083E8A2C5C6","timestamp":sj,"nonce":"AE6547AB-B110-49E5-8905-092DEA7A06D1","longitude":"0.000000","applictionVersion":"60206","latitude":"0.000000","isNewReport":1,"orderVersion":"2.2","userId":"95043b3f2c25448981adb07191050c72","token":"eyJhbGciOiJIUzI1NiJ9.eyJqdGkiOiI5NTA0M2IzZjJjMjU0NDg5ODFhZGIwNzE5MTA1MGM3MiIsInN1YiI6IntcInVzZXJTb3VyY2VcIjpcIkFQUFwiLFwib3NUeXBlXCI6XCJpT1NcIixcImRldmljZUlkXCI6XCI2MzlGOTk3Qi1GNUNGLTQ4NzAtOTdEMC04ODg2MUNBNjBGQTJcIn0iLCJpYXQiOjE3MTkyNDQ3MTYsImV4cCI6MTcyMTgzNjcxNn0.by47Z4iOp92a1v9wVtI_RAYi4xmlZcqj82ndlCzeToA","applictionType":"APP","signType":"MD5","carNo":chepai},
          {"privacyOption":1,"sign":"0FF395FAFBA06DEB5AF23D84E21D0F56","timestamp":sj,"nonce":"44DC1CCF-2D23-454C-9F1E-4894869DFBEE","longitude":"0.000000","applictionVersion":"60206","latitude":"0.000000","isNewReport":1,"orderVersion":"2.2","userId":"cc3e3c204a5a425a9ebc762fa52c1534","token":"eyJhbGciOiJIUzI1NiJ9.eyJqdGkiOiJjYzNlM2MyMDRhNWE0MjVhOWViYzc2MmZhNTJjMTUzNCIsInN1YiI6IntcInVzZXJTb3VyY2VcIjpcIkFQUFwiLFwib3NUeXBlXCI6XCJpT1NcIixcImRldmljZUlkXCI6XCI2MzlGOTk3Qi1GNUNGLTQ4NzAtOTdEMC04ODg2MUNBNjBGQTJcIn0iLCJpYXQiOjE3MTkyNDcyOTcsImV4cCI6MTcyMTgzOTI5N30.nTvVQTyMmDdm00i57KImeMg5HbLEaw_knDWD0otwmfQ","applictionType":"APP","signType":"MD5","carNo":chepai},
          {"privacyOption":1,"sign":"8C251A7A927BEA24E6A4C390DACD7ED5","timestamp":sj,"nonce":"C13A3FA4-D99B-433A-890B-FAA9D32F72D0","longitude":"0.000000","applictionVersion":"60206","latitude":"0.000000","isNewReport":1,"orderVersion":"2.2","userId":"9d8876f2afb4497f942b8e3c051bb40a","token":"eyJhbGciOiJIUzI1NiJ9.eyJqdGkiOiI5ZDg4NzZmMmFmYjQ0OTdmOTQyYjhlM2MwNTFiYjQwYSIsInN1YiI6IntcInVzZXJTb3VyY2VcIjpcIkFQUFwiLFwib3NUeXBlXCI6XCJpT1NcIixcImRldmljZUlkXCI6XCI2MzlGOTk3Qi1GNUNGLTQ4NzAtOTdEMC04ODg2MUNBNjBGQTJcIn0iLCJpYXQiOjE3MTkyNDc0NTMsImV4cCI6MTcyMTgzOTQ1M30.9zYHSQ6tBICImq2a_92pBF5rj4zGD9mUoNU_jSiXKyI","applictionType":"APP","signType":"MD5","carNo":chepai},
          {"privacyOption":1,"sign":"88938A22ABBFC57D89A8E92728D2E7AB","timestamp":sj,"nonce":"284ABFB6-632F-4C0D-B8A3-A8310D8CD8F2","longitude":"0.000000","applictionVersion":"60206","latitude":"0.000000","isNewReport":1,"orderVersion":"2.2","userId":"cb51c28747db4fe0a4129ba242a4d2cc","token":"eyJhbGciOiJIUzI1NiJ9.eyJqdGkiOiJjYjUxYzI4NzQ3ZGI0ZmUwYTQxMjliYTI0MmE0ZDJjYyIsInN1YiI6IntcInVzZXJTb3VyY2VcIjpcIkFQUFwiLFwib3NUeXBlXCI6XCJpT1NcIixcImRldmljZUlkXCI6XCI2MzlGOTk3Qi1GNUNGLTQ4NzAtOTdEMC04ODg2MUNBNjBGQTJcIn0iLCJpYXQiOjE3MTkyNDc2NzAsImV4cCI6MTcyMTgzOTY3MH0.-WGqCuh8bKsl-5m8BYbnC10LUjP7V7R8tsG6XCT4B5I","applictionType":"APP","signType":"MD5","carNo":chepai},
          {"privacyOption":1,"sign":"A5696FA94A7BD1880BF4A5CDB4B442DD","timestamp":sj,"nonce":"9FBEB2A5-496C-43BF-B9A5-A8FA815A757B","longitude":"0.000000","applictionVersion":"60206","latitude":"0.000000","isNewReport":1,"orderVersion":"2.2","userId":"ee2a08fc2c234c45b4a17ca3fe7f5f75","token":"eyJhbGciOiJIUzI1NiJ9.eyJqdGkiOiJlZTJhMDhmYzJjMjM0YzQ1YjRhMTdjYTNmZTdmNWY3NSIsInN1YiI6IntcInVzZXJTb3VyY2VcIjpcIkFQUFwiLFwib3NUeXBlXCI6XCJpT1NcIixcImRldmljZUlkXCI6XCI2MzlGOTk3Qi1GNUNGLTQ4NzAtOTdEMC04ODg2MUNBNjBGQTJcIn0iLCJpYXQiOjE3MTkyNDc5NzQsImV4cCI6MTcyMTgzOTk3NH0.MVJ4nrVqWRyRMcvVVm8AgGxz5ttVxrwJzlZUXLQBMP0","applictionType":"APP","signType":"MD5","carNo":chepai},
          {"privacyOption":1,"sign":"3DEB14B7D14596C1EEC789CD260F7DAE","timestamp":sj,"nonce":"33305574-0696-40D8-ACDB-5842152CEE64","longitude":"0.000000","applictionVersion":"60206","latitude":"0.000000","isNewReport":1,"orderVersion":"2.2","userId":"1828d7b1989d4520bfbc3aa77585b36e","token":"eyJhbGciOiJIUzI1NiJ9.eyJqdGkiOiIxODI4ZDdiMTk4OWQ0NTIwYmZiYzNhYTc3NTg1YjM2ZSIsInN1YiI6IntcInVzZXJTb3VyY2VcIjpcIkFQUFwiLFwib3NUeXBlXCI6XCJpT1NcIixcImRldmljZUlkXCI6XCI2MzlGOTk3Qi1GNUNGLTQ4NzAtOTdEMC04ODg2MUNBNjBGQTJcIn0iLCJpYXQiOjE3MTkyNDgxNDgsImV4cCI6MTcyMTg0MDE0OH0.mgZz23gCu4ClhGk0RmSZTw88vl6TZEOi9l-QqyeCv5U","applictionType":"APP","signType":"MD5","carNo":chepai},
          {"privacyOption":1,"sign":"39707F79F8ECDCC416CA3CAD678EA56D","timestamp":sj,"nonce":"BCD58CA6-14D5-4456-AEC8-D3BDBB9793C5","longitude":"0.000000","applictionVersion":"60209","latitude":"0.000000","isNewReport":1,"orderVersion":"2.2","userId":"2a51c88af32e4108b3eebfd5053f8b49","token":"eyJhbGciOiJIUzI1NiJ9.eyJqdGkiOiIyYTUxYzg4YWYzMmU0MTA4YjNlZWJmZDUwNTNmOGI0OSIsInN1YiI6IntcInVzZXJTb3VyY2VcIjpcIkFQUFwiLFwib3NUeXBlXCI6XCJpT1NcIixcImRldmljZUlkXCI6XCI2MzlGOTk3Qi1GNUNGLTQ4NzAtOTdEMC04ODg2MUNBNjBGQTJcIn0iLCJpYXQiOjE3MjM4NzU0NjQsImV4cCI6MTcyNjQ2NzQ2NH0.iofdBUuSvmmNhIP873Via6DfVKWhbCxMQObNff3aPRo","applictionType":"APP","signType":"MD5","carNo":chepai}
          
        ]
        yzm1 = yzm[jtchs]     #获取yzm第几行第几个
        jtchs = jtchs + 1  #验证码行数加1
        #print(yzm)
        url_jietingche = f"https://sytgate.jslife.com.cn/core-gateway/order/carno/pay/appindex"
        headers_jietingche = {
          "Host":"sytgate.jslife.com.cn",
          "Content-Type":"application/json;charset=utf-8",
          "Accept-Encoding":"gzip, deflate, br",
         #"Cookie":"acw_tc=0a47318117188643887918036e005c7d5cd5d0f60abfe56e81dce7fb1f3416",
          "Connection":"keep-alive",
          "Accept":"*/*",
          "User-Agent":"JTC/6.2.6 (iPhone; iOS 17.3; Scale/2.00)Accept-Language: zh-Hans-CN;q=1",
         #"UC_ID":"639F997B-F5CF-4870-97D0-88861CA60FA2",
          
        }
        #data_jietingche = {"privacyOption":1,"sign":"EAE82B79CCC871EEA2D38BAC4B85EA42","timestamp":sj,"nonce":"F2AC203E-B489-4463-A6F4-15691A78B18B","longitude":"0.000000","applictionVersion":"60206","latitude":"0.000000","isNewReport":1,"orderVersion":"2.2","userId":"78226a34c1954b0f949235e6f50886fc","token":"eyJhbGciOiJIUzI1NiJ9.eyJqdGkiOiI3ODIyNmEzNGMxOTU0YjBmOTQ5MjM1ZTZmNTA4ODZmYyIsInN1YiI6IntcInVzZXJTb3VyY2VcIjpcIkFQUFwiLFwib3NUeXBlXCI6XCJpT1NcIixcImRldmljZUlkXCI6XCI2MzlGOTk3Qi1GNUNGLTQ4NzAtOTdEMC04ODg2MUNBNjBGQTJcIn0iLCJpYXQiOjE3MTkyMDgzNzAsImV4cCI6MTcyMTgwMDM3MH0.1ugV9OYO-NJPgb_Ao88h28gc7albgOCZFIB4DZQ4qaA","applictionType":"APP","signType":"MD5","carNo":chepai}
        data_jietingche = yzm1
        try:
            r1 = requests.post(url=url_jietingche, headers=headers_jietingche, json=data_jietingche)
            r1.raise_for_status()
        except:
            print(f"\n请求异常：{chepai}  {ptmc} \n")
        else:
          r11 = r1.text
          #print(f"另外一张{r11}")
          success = re.findall('(?<=success\":).*?(?=\})',r11)
          message = re.findall('(?<=message\":\").*?(?=\")',r11)
          reqId = re.findall('(?<=reqId\":\").*?(?=\")',r11)
          if success == []:
              print
          else:
            success = success[0]
            if success == "false":
                message = re.findall('(?<=message\":\").*?(?=\")',r11)
                if message ==[]:
                    reqId = re.findall('(?<=reqId\":\").*?(?=\")',r11)
                    if reqId == []:
                        text = f"=JTC=停止挨批废了"
                        问题结果 = 发送问题(text)
                        if 问题结果:
                            print(问题结果)
                        sys.exit()#停止运行
          dzid = re.findall('(?<=parkCode\":\").*?(?=\")',r11)
          if dzid == []:
              with open(rz100, "a", encoding="utf-8") as file:
                  file.write(f"捷停车-车牌：{chepai}=={r11}\n\n")
          else:
            dzid = dzid[0]
            je = re.findall('(?<=serviceFee\":).*?(?=\,)',r11)
            if je == []:
                je = "金额不确定"
            else:
                je = je[0]
            tl = re.findall('(?<=serviceTime\":).*?(?=\,)',r11)
            if tl == []:
                tl = "停留时间未知"
            else:
                tl = tl[0]
                tl = int(tl)#字符串 转换数字 
              # 秒数  转换?天?小时?分钟?秒
                m, s = divmod(tl, 60)#变量秒数,秒数
                h, m = divmod(m, 60)#转换分钟数
                d, h = divmod(h, 24)#转换天数+小时
                tl = f"{d}天{h}时{m}分{s}秒"
            xz = re.findall('(?<=retmsg\":\").*?(?=\")',r11)
            sj = re.findall('(?<=startTime\":\").*?(?=\")',r11)
            if sj == []:
                sj = "时间未知"
            else:
                sj = sj[0]
            time.sleep(a) #等待随机5-10秒一个
            url_jietingche2 = f"https://psbg.jparking.cn/cw-gateway/park-search/share/v2/query_sharespace_list"
            headers_jietingche2 = {
                "Content-Type":"application/json;charset=UTF-8",
                "User-Agent":"Mozilla/5.0 (iPhone; CPU iPhone OS 17_3 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Mobile/15E148 MicroMessenger/8.0.47(0x18002f2b) NetType/WIFI Language/zh_CN"
            }
            data_jietingche2 = {"parkCode":dzid,"platform":"WX_JTC","pageIndex":1,"pageSize":3,"shareCode":"","isDistributor":0}
            try:
                r2 = requests.post(url=url_jietingche2, headers=headers_jietingche2, json=data_jietingche2)
                r2.raise_for_status()
            except:
                print(f"\n请求异常：{chepai}  {ptmc}\n")
            else:
              r22 = r2.text
            地址 = ""
            dz = re.findall('(?<=parkName\":\").*?(?=\")',r22)
            if dz != []:
                地址 = f"{地址}地址：{dz[0]}\n"
            dz = re.findall('(?<=address\":\").*?(?=\")',r22)
            if dz != []:
                地址 = f"{地址}地址：{dz[0]}\n"
            dz = re.findall('(?<=canton\":\").*?(?=\")',r22)
            if dz != []:
                地址 = f"{地址}地址：{dz[0]}\n"
            dz = re.findall('(?<=longitde\":).*?(?=\})',r22)
            if dz != []:
                地址 = f"{地址}经纬：https://uri.amap.com/marker?markers={dz[0]},"
            else:
                dz = re.findall('(?<=longitude\":).*?(?=\})',r22)
                if dz != []:
                    地址 = f"{地址}经纬：https://uri.amap.com/marker?markers={dz[0]},"
            dz = re.findall('(?<=latitude\":).*?(?=,)',r22)
            if dz != []:
                地址 = f"{地址}{dz[0]}&src=uriapi&innersrc=uriapi\n"
            dz = re.findall('(?<=parkCode\":\").*?(?=\")',r22)
            if dz != []:
                地址 = f"{地址}编号：{dz[0]}\n"
            dz = re.findall('(?<=parkName\":\").*?(?=\")',r22)
            if dz == []:
                dz = "智慧停车场"
            else:
                dz = dz[0]
            if reqId == []:
                print
            else:
              reqId1 = reqId[0]
              time.sleep(a) #等待随机5-10秒一个
              url_jietingche3 = f"https://sytgate.jslife.com.cn/core-gateway/car/query/bind/info"
              headers_jietingche3 = {
                  "Content-Type":"application/json",
                  "User-Agent":"Mozilla/5.0 (iPhone; CPU iPhone OS 17_3 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Mobile/15E148 MicroMessenger/8.0.47(0x18002f2b) NetType/WIFI Language/zh_CN"
              }
              data_jietingche3 = {
                  "reqId":reqId1,
                  "plateColor":"BLUE",
                  "userId":"",
                  "carNo":chepai
              }
              try:
                  r3 = requests.post(url=url_jietingche3, headers=headers_jietingche3, json=data_jietingche3)
                  r3.raise_for_status()
              except:
                  print(f"\n请求异常：{chepai}  {ptmc}\n")
              else:
                r33 = r3.text
              #print(r33)
                sjh = re.findall('(?<=telephone\":\").*?(?=\")',r33)
                if sjh == []:
                    sjh = "没有绑定"
                else:
                    sjh = sjh[0]
            time.sleep(a) #等待随机5-10秒一个
            url_jietingche4 = f"https://psbg.jparking.cn/cw-gateway/cwzg/v2/search_park"
            headers_jietingche4 = {
                "Content-Type":"application/json;charset=UTF-8",
                "User-Agent":"Mozilla/5.0 (iPhone; CPU iPhone OS 17_3 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Mobile/15E148 MicroMessenger/8.0.47(0x18002f2b) NetType/WIFI Language/zh_CN"
            }
            data_jietingche4 = {
                "pageSize" : 20,
                "parkName" : dz,
                "latitude" : 36.910924547299565,
                "userId" : "",
                "longitude" : 117.4133836971231,
                "pageIndex" : 1
            }
            try:
                r4 = requests.post(url=url_jietingche4, headers=headers_jietingche4, json=data_jietingche4)
                r4.raise_for_status()
            except:
                print(f"\n请求异常：{chepai}  {ptmc}\n")
            else:
              r44 = r4.text
              dz1 = re.findall('(?<=parkName\":\").*?(?=\")',r44)
              dz2 = re.findall('(?<=address\":\").*?(?=\")',r44)
              jd = re.findall('(?<=longitude\":).*?(?=\,)',r44)
              wd = re.findall('(?<=latitude\":).*?(?=\,)',r44)
              if dz1 == []:
                  print
              else:
                  dz1 = dz1[0]
              if dz2 == []:
                  print
              else:
                  dz2 = dz2[0]
              if jd == []:
                  print
              else:
                  jd = jd[0]
              if wd == []:
                  print
              else:
                  wd = wd[0]
              qb = r44
              if xz == []:
                  print
              else:
                xz = xz[0]
                if xz == "未入场":
                    pass
                else:
                    text = f"平台：{ptmc}\n车牌：{chepai}\n{地址}入场：{sj}\n停留：{tl}\n性质：{xz}\n绑定：{sjh}\n金额：{je}元\n\n地址：{dz1}===>{dz2}\n经纬度：{jd},{wd}\n\n\n\n\n第{jtchs}个ID"
                    print(text)
                    检测结果 = 发送检测(text, f"{ptmc}  {chepai}  {sj}")
                    if 检测结果:
                        print(检测结果)
                    
    print(f"2捷停车第{xhcs}遍运行结束,等待{xhjg}秒继续")
    time.sleep(xhjg)
  print("第2捷停车结束")

def xc3():
  xhcs = 0   #循环次数
  xhjg = xhjg1 * 60#设置分钟数
  ydths = 0  #一点停ID起步点数
  for i in range(xhzs):  #循环次数设置
    xhcs = xhcs + 1
    for chepai in 列表车牌:
        chepai1 = urllib.parse.quote(chepai)
        #a=random.randrange(1,3)
        #time.sleep(a)#强制等待
        with open(TZrz0, "r", encoding="utf-8") as tzrz:
            tzrz = tzrz.readlines()[-1].strip()
            if tzrz == "停止":
                sys.exit()#停止运行
            while tzrz == "暂停":
                time.sleep(60)
                with open(TZrz0, "r", encoding="utf-8") as tzrz:
                    tzrz = tzrz.readlines()[-1].strip()
        a=random.randrange(15,30)
        #print(f"等待{a}秒")
        time.sleep(a) #等待随机5-10秒一个
        sj = (int(time.mktime(time.localtime(time.time()))))
        sj13=random.randrange(100,333)
        sj = f"{sj}{sj13}"  #13位时间戳
        #print("时间戳====",sj)
######     一点停        ######
        project_id = "847057"
        ptmc = "003"
        """
        with open("ydtyzm.txt", "r") as f:
            lines = f.readlines()
            yzm = lines[-1]
            yzm = yzm.strip()
            ydths = ydths + 1  #验证码行数加1
        """
        yzm = "69b0ac1396774c4ab1438c030857e894"
        ydths = ydths + 1  #验证码行数加1
        if ydths == ydtids:
            ydths = 0  #验证码行数恢复初始值
            url_ydtcs1 = f"https://eb.fsydservice.com/boutique_mall//ydtApp/park/getFeeForVisitor"
            headers_ydtcs1 = {
                "Host":"eb.fsydservice.com",
                "Content-Type":"application/json",
                "Accept-Encoding":"gzip, deflate, br",
                "Connection":"keep-alive",
                "Accept":"*/*",
                "User-Agent":"Mozilla/5.0 (iPhone; CPU iPhone OS 17_3 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Mobile/15E148 Html5Plus/1.0 (Immersed/44) uni-app",
                "Authorization":yzm,
                
                "Accept-Language":"zh-CN,zh-Hans;q=0.9"
            }
            data_ydtcs1 = {
                "carCode":"京A99999",
                "carNoColor":0
            }
            r1 = requests.post(url=url_ydtcs1, headers=headers_ydtcs1, json=data_ydtcs1)
            #r1 = requests.get(url=url_ydtcs1, headers=headers_ydtcs1)
            r11 = r1.text
            parkName = re.findall('(?<=parkName\":\").*?(?=\")',r11)
            if parkName == []:
                time.sleep(5)
                print(f"一点停京A99999\n{r11}")
                url_ydtcs2 = f"https://eb.fsydservice.com/boutique_mall//ydtApp/park/getFeeForVisitor"
                headers_ydtcs2 = {
                    "Host":"eb.fsydservice.com",
                    "Content-Type":"application/json",
                    "Accept-Encoding":"gzip, deflate, br",
                    "Connection":"keep-alive",
                    "Accept":"*/*",
                    "User-Agent":"Mozilla/5.0 (iPhone; CPU iPhone OS 17_3 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Mobile/15E148 Html5Plus/1.0 (Immersed/44) uni-app",
                    "Authorization":yzm,
                    
                    "Accept-Language":"zh-CN,zh-Hans;q=0.9"
                }
                data_ydtcs2 = {
                    "carCode":"京A88888",
                    "carNoColor":0
                }
                r2 = requests.post(url=url_ydtcs2, headers=headers_ydtcs2, json=data_ydtcs2)
                #r2 = requests.get(url=url_ydtcs2, headers=headers_ydtcs2)
                r22 = r2.text
                parkName = re.findall('(?<=parkName\":\").*?(?=\")',r22)
                if parkName == []:
                    time.sleep(5)
                    print(f"一点停京A88888\n{r22}")
                    url_hqsjh3 = f"http://h5.yezi86.com:90/api/get_mobile"
                    headers_hqsjh3 = {
                        "Host":"h5.yezi86.com:90",
                        "Content-Type":"application/x-www-form-urlencoded",
                        "Origin":"http://h5.yezi86.com:90",
                        "Accept-Encoding":"gzip, deflate",
                        "Connection":"keep-alive",
                        "Accept":"application/json, text/plain, */*",
                        "User-Agent":"Mozilla/5.0 (iPhone; CPU iPhone OS 17_6_1 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.6 Mobile/15E148 Safari/604.1",
                        "Referer":"http://h5.yezi86.com:90/",
                        
                        "Accept-Language":"zh-CN,zh-Hans;q=0.9"
                    }
                    data_hqsjh3 = f"token=fzwq4gzNBmq1Lf08TPzMbA/OZ2FDYz8Z4O3ZBJMK8ZSyAoDLhc7lMQBlNDXHfENeMMh+x4NjBvIa2ku+qNYbHa1l+RaYvbqnvxEd0JKSryczkfVqbvRTqv+xt/emEh/ZiLctxtU8XcHShWErQcIiGzvLGZbDNlax7qWx3MokXH8=;project_id={ydtyzid};project_type=1;operator=2;loop=1"
                    r3 = requests.post(url=url_hqsjh3, headers=headers_hqsjh3, data=data_hqsjh3)
                    #r3 = requests.get(url=url_hqsjh3, headers=headers_hqsjh3)
                    r33 = r3.text
                    print(r33)
                    mobile = re.findall('(?<=mobile\":\").*?(?=\")',r33)
                    if mobile == []:
                      time.sleep(1)
                      url_hqsjh3 = f"http://h5.yezi86.com:90/api/get_mobile"
                      headers_hqsjh3 = {
                        "Host":"h5.yezi86.com:90",
                        "Content-Type":"application/x-www-form-urlencoded",
                        "Origin":"http://h5.yezi86.com:90",
                        "Accept-Encoding":"gzip, deflate",
                        "Connection":"keep-alive",
                        "Accept":"application/json, text/plain, */*",
                        "User-Agent":"Mozilla/5.0 (iPhone; CPU iPhone OS 17_6_1 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.6 Mobile/15E148 Safari/604.1",
                        "Referer":"http://h5.yezi86.com:90/",
                        
                        "Accept-Language":"zh-CN,zh-Hans;q=0.9"
                      }
                      data_hqsjh3 = f"token=fzwq4gzNBmq1Lf08TPzMbA/OZ2FDYz8Z4O3ZBJMK8ZSyAoDLhc7lMQBlNDXHfENeMMh+x4NjBvIa2ku+qNYbHa1l+RaYvbqnvxEd0JKSryczkfVqbvRTqv+xt/emEh/ZiLctxtU8XcHShWErQcIiGzvLGZbDNlax7qWx3MokXH8=;project_id={ydtyzid};project_type=1;operator=2;loop=1"
                      r3 = requests.post(url=url_hqsjh3, headers=headers_hqsjh3, data=data_hqsjh3)
                      #r3 = requests.get(url=url_hqsjh3, headers=headers_hqsjh3)
                      r33 = r3.text
                      print(r33)
                      mobile = re.findall('(?<=mobile\":\").*?(?=\")',r33)
                      if mobile == []:
                        time.sleep(1)
                        url_hqsjh3 = f"http://h5.yezi86.com:90/api/get_mobile"
                        headers_hqsjh3 = {
                            "Host":"h5.yezi86.com:90",
                            "Content-Type":"application/x-www-form-urlencoded",
                            "Origin":"http://h5.yezi86.com:90",
                            "Accept-Encoding":"gzip, deflate",
                            "Connection":"keep-alive",
                            "Accept":"application/json, text/plain, */*",
                            "User-Agent":"Mozilla/5.0 (iPhone; CPU iPhone OS 17_6_1 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.6 Mobile/15E148 Safari/604.1",
                            "Referer":"http://h5.yezi86.com:90/",
                            
                            "Accept-Language":"zh-CN,zh-Hans;q=0.9"
                        }
                        data_hqsjh3 = f"token=fzwq4gzNBmq1Lf08TPzMbA/OZ2FDYz8Z4O3ZBJMK8ZSyAoDLhc7lMQBlNDXHfENeMMh+x4NjBvIa2ku+qNYbHa1l+RaYvbqnvxEd0JKSryczkfVqbvRTqv+xt/emEh/ZiLctxtU8XcHShWErQcIiGzvLGZbDNlax7qWx3MokXH8=;project_id={ydtyzid};project_type=1;operator=2;loop=1"
                        r3 = requests.post(url=url_hqsjh3, headers=headers_hqsjh3, data=data_hqsjh3)
                        #r3 = requests.get(url=url_hqsjh3, headers=headers_hqsjh3)
                        r33 = r3.text
                        print(r33)
                        mobile = re.findall('(?<=mobile\":\").*?(?=\")',r33)
                        if mobile == []:
                            time.sleep(1)
                            mobile = "19930222558"
                        else:
                            mobile = mobile[0]
                            time.sleep(1)
                      else:
                        mobile = mobile[0]
                        time.sleep(1)
                    else:
                        mobile = mobile[0]
                        time.sleep(1)
                    #发送验证码
                    url_ydtdl4 = f"https://eb.fsydservice.com/boutique_mall/app/user/sendVerificationCode?phone={mobile}"
                    headers_ydtdl4 = {
                        "Host":"eb.fsydservice.com",
                        "Content-Type":"application/json",
                        "Accept-Encoding":"gzip, deflate, br",
                        "Connection":"keep-alive",
                        "Accept":"*/*",
                        "User-Agent":"Mozilla/5.0 (iPhone; CPU iPhone OS 17_3 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Mobile/15E148 Html5Plus/1.0 (Immersed/44) uni-app",
                        "Authorization":"",
                        
                        "Accept-Language":"zh-CN,zh-Hans;q=0.9"
                    }
                    data_ydtdl4 = {
                            
                    }
                    r4 = requests.post(url=url_ydtdl4, headers=headers_ydtdl4, json=data_ydtdl4)
                        #r4 = requests.get(url=url_ydtdl4, headers=headers_ydtdl4)
                    r44 = r4.text
                    print(r44)
                    time.sleep(25)
                    url_ydtyzm5 = f"http://h5.yezi86.com:90/api/get_message"
                    headers_ydtyzm5 = {
                        "Host":"h5.yezi86.com:90",
                        "Content-Type":"application/x-www-form-urlencoded",
                        "Origin":"http://h5.yezi86.com:90",
                        "Accept-Encoding":"gzip, deflate",
                        "Connection":"keep-alive",
                        "Accept":"application/json, text/plain, */*",
                        "User-Agent":"Mozilla/5.0 (iPhone; CPU iPhone OS 17_6_1 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.6 Mobile/15E148 Safari/604.1",
                        "Referer":"http://h5.yezi86.com:90/",
                        
                        "Accept-Language":"zh-CN,zh-Hans;q=0.9"
                    }
                    data_ydtyzm5 = f"token=fzwq4gzNBmq1Lf08TPzMbA/OZ2FDYz8Z4O3ZBJMK8ZSyAoDLhc7lMQBlNDXHfENeMMh+x4NjBvIa2ku+qNYbHa1l+RaYvbqnvxEd0JKSryczkfVqbvRTqv+xt/emEh/ZiLctxtU8XcHShWErQcIiGzvLGZbDNlax7qWx3MokXH8=;phone_num={mobile};project_type=1;project_id={ydtyzid}"
                    r5 = requests.post(url=url_ydtyzm5, headers=headers_ydtyzm5, data=data_ydtyzm5)
                        #r5 = requests.get(url=url_ydtyzm5, headers=headers_ydtyzm5)
                    r55 = r5.text
                    print(r55)
                    code = re.findall('(?<=code\":\").*?(?=\")',r55)
                    if code == []:
                        time.sleep(25)
                        url_ydtyzm5 = f"http://h5.yezi86.com:90/api/get_message"
                        headers_ydtyzm5 = {
                            "Host":"h5.yezi86.com:90",
                            "Content-Type":"application/x-www-form-urlencoded",
                            "Origin":"http://h5.yezi86.com:90",
                            "Accept-Encoding":"gzip, deflate",
                            "Connection":"keep-alive",
                            "Accept":"application/json, text/plain, */*",
                            "User-Agent":"Mozilla/5.0 (iPhone; CPU iPhone OS 17_6_1 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.6 Mobile/15E148 Safari/604.1",
                            "Referer":"http://h5.yezi86.com:90/",
                            
                            "Accept-Language":"zh-CN,zh-Hans;q=0.9"
                        }
                        data_ydtyzm5 = f"token=fzwq4gzNBmq1Lf08TPzMbA/OZ2FDYz8Z4O3ZBJMK8ZSyAoDLhc7lMQBlNDXHfENeMMh+x4NjBvIa2ku+qNYbHa1l+RaYvbqnvxEd0JKSryczkfVqbvRTqv+xt/emEh/ZiLctxtU8XcHShWErQcIiGzvLGZbDNlax7qWx3MokXH8=;phone_num={mobile};project_type=1;project_id={ydtyzid}"
                        r5 = requests.post(url=url_ydtyzm5, headers=headers_ydtyzm5, data=data_ydtyzm5)
                        #r5 = requests.get(url=url_ydtyzm5, headers=headers_ydtyzm5)
                        r55 = r5.text
                        print(r55)
                        code = re.findall('(?<=code\":\").*?(?=\")',r55)
                        if code == []:
                          time.sleep(25)
                          url_ydtyzm5 = f"http://h5.yezi86.com:90/api/get_message"
                          headers_ydtyzm5 = {
                            "Host":"h5.yezi86.com:90",
                            "Content-Type":"application/x-www-form-urlencoded",
                            "Origin":"http://h5.yezi86.com:90",
                            "Accept-Encoding":"gzip, deflate",
                            "Connection":"keep-alive",
                            "Accept":"application/json, text/plain, */*",
                            "User-Agent":"Mozilla/5.0 (iPhone; CPU iPhone OS 17_6_1 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.6 Mobile/15E148 Safari/604.1",
                            "Referer":"http://h5.yezi86.com:90/",
                            
                            "Accept-Language":"zh-CN,zh-Hans;q=0.9"
                          }
                          data_ydtyzm5 = f"token=fzwq4gzNBmq1Lf08TPzMbA/OZ2FDYz8Z4O3ZBJMK8ZSyAoDLhc7lMQBlNDXHfENeMMh+x4NjBvIa2ku+qNYbHa1l+RaYvbqnvxEd0JKSryczkfVqbvRTqv+xt/emEh/ZiLctxtU8XcHShWErQcIiGzvLGZbDNlax7qWx3MokXH8=;phone_num={mobile};project_type=1;project_id={ydtyzid}"
                          r5 = requests.post(url=url_ydtyzm5, headers=headers_ydtyzm5, data=data_ydtyzm5)
                          #r5 = requests.get(url=url_ydtyzm5, headers=headers_ydtyzm5)
                          r55 = r5.text
                          print(r55)
                          code = re.findall('(?<=code\":\").*?(?=\")',r55)
                          if code == []:
                            #发送验证码
                            url_ydtdl4 = f"https://eb.fsydservice.com/boutique_mall/app/user/sendVerificationCode?phone={mobile}"
                            headers_ydtdl4 = {
                                "Host":"eb.fsydservice.com",
                                "Content-Type":"application/json",
                                "Accept-Encoding":"gzip, deflate, br",
                                "Connection":"keep-alive",
                                "Accept":"*/*",
                                "User-Agent":"Mozilla/5.0 (iPhone; CPU iPhone OS 17_3 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Mobile/15E148 Html5Plus/1.0 (Immersed/44) uni-app",
                                "Authorization":"",
                                
                                "Accept-Language":"zh-CN,zh-Hans;q=0.9"
                            }
                            data_ydtdl4 = {
                            
                            }
                            r4 = requests.post(url=url_ydtdl4, headers=headers_ydtdl4, json=data_ydtdl4)
                            #r4 = requests.get(url=url_ydtdl4, headers=headers_ydtdl4)
                            r44 = r4.text
                            print(r44)
                            time.sleep(25)
                            url_ydtyzm5 = f"http://h5.yezi86.com:90/api/get_message"
                            headers_ydtyzm5 = {
                                "Host":"h5.yezi86.com:90",
                                "Content-Type":"application/x-www-form-urlencoded",
                                "Origin":"http://h5.yezi86.com:90",
                                "Accept-Encoding":"gzip, deflate",
                                "Connection":"keep-alive",
                                "Accept":"application/json, text/plain, */*",
                                "User-Agent":"Mozilla/5.0 (iPhone; CPU iPhone OS 17_6_1 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.6 Mobile/15E148 Safari/604.1",
                                "Referer":"http://h5.yezi86.com:90/",
                                
                                "Accept-Language":"zh-CN,zh-Hans;q=0.9"
                            }
                            data_ydtyzm5 = f"token=fzwq4gzNBmq1Lf08TPzMbA/OZ2FDYz8Z4O3ZBJMK8ZSyAoDLhc7lMQBlNDXHfENeMMh+x4NjBvIa2ku+qNYbHa1l+RaYvbqnvxEd0JKSryczkfVqbvRTqv+xt/emEh/ZiLctxtU8XcHShWErQcIiGzvLGZbDNlax7qWx3MokXH8=;phone_num={mobile};project_type=1;project_id={ydtyzid}"
                            r5 = requests.post(url=url_ydtyzm5, headers=headers_ydtyzm5, data=data_ydtyzm5)
                            #r5 = requests.get(url=url_ydtyzm5, headers=headers_ydtyzm5)
                            r55 = r5.text
                            print(r55)
                            code = re.findall('(?<=code\":\").*?(?=\")',r55)
                            if code == []:
                              time.sleep(25)
                              url_ydtyzm5 = f"http://h5.yezi86.com:90/api/get_message"
                              headers_ydtyzm5 = {
                                "Host":"h5.yezi86.com:90",
                                "Content-Type":"application/x-www-form-urlencoded",
                                "Origin":"http://h5.yezi86.com:90",
                                "Accept-Encoding":"gzip, deflate",
                                "Connection":"keep-alive",
                                "Accept":"application/json, text/plain, */*",
                                "User-Agent":"Mozilla/5.0 (iPhone; CPU iPhone OS 17_6_1 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.6 Mobile/15E148 Safari/604.1",
                                "Referer":"http://h5.yezi86.com:90/",
                                
                                "Accept-Language":"zh-CN,zh-Hans;q=0.9"
                              }
                              data_ydtyzm5 = f"token=fzwq4gzNBmq1Lf08TPzMbA/OZ2FDYz8Z4O3ZBJMK8ZSyAoDLhc7lMQBlNDXHfENeMMh+x4NjBvIa2ku+qNYbHa1l+RaYvbqnvxEd0JKSryczkfVqbvRTqv+xt/emEh/ZiLctxtU8XcHShWErQcIiGzvLGZbDNlax7qWx3MokXH8=;phone_num={mobile};project_type=1;project_id={ydtyzid}"
                              r5 = requests.post(url=url_ydtyzm5, headers=headers_ydtyzm5, data=data_ydtyzm5)
                            #r5 = requests.get(url=url_ydtyzm5, headers=headers_ydtyzm5)
                              r55 = r5.text
                              print(r55)
                              code = re.findall('(?<=code\":\").*?(?=\")',r55)
                              if code == []:
                                text = f"一点停{mobile}=没有收到验证码"
                                问题结果 = 发送问题(text)
                                if 问题结果:
                                    print(问题结果)
                                sys.exit()#停止运行
                    code = code[0]
                    #添加验证码
                    url_ydtid6 = f"https://eb.fsydservice.com/boutique_mall/ydtApp/user/loginByPhone?phone={mobile}&smsCode={code}"
                    headers_ydtid6 = {
                        "Host":"eb.fsydservice.com",
                        "Connection":"keep-alive",
                        "Accept":"*/*",
                        "User-Agent":"Mozilla/5.0 (iPhone; CPU iPhone OS 17_3 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Mobile/15E148 Html5Plus/1.0 (Immersed/44) uni-app",
                        "Authorization":"",
                        "Accept-Language":"zh-CN,zh-Hans;q=0.9",
                        "Accept-Encoding":"gzip, deflate, br"
                    }
                            #r6 = requests.post(url=url_ydtid6, headers=headers_ydtid6, json=data_ydtid6)
                    r6 = requests.get(url=url_ydtid6, headers=headers_ydtid6)
                    r66 = r6.text
                    print(r66)
                    token = re.findall('(?<=token\":\").*?(?=\")',r66)
                    url_fs = f"https://push.showdoc.com.cn/server/api/push/aec98925d46aa6b531c76c26b38587972027272013?title=一点停{mobile}-{code}&content={token}=减0.1"
                    fs = requests.get(url=url_fs)
                    if token == []:
                        print
                    else:
                        yzm = token[0]
                        with open("ydtyzm.txt", "a", encoding="utf-8") as file:
                            file.write(f"\n{yzm}")
                            time.sleep(5)
                    #拉黑手机号
                    url_ydtid7 = f"http://az.yezi56.com:90/api/add_blacklist"
                    headers_ydtid7 = {
                        "Host":"az.yezi56.com:90",
                        "Content-Type":"application/x-www-form-urlencoded",
                        "Origin":"http://h5.yezi66.net:90",
                        "Accept-Encoding":"gzip, deflate",
                        "Connection":"keep-alive",
                        "Accept":"application/json, text/plain, */*",
                        "User-Agent":"Mozilla/5.0 (iPhone; CPU iPhone OS 17_3 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.3 Mobile/15E148 Safari/604.1",
                        "Referer":"http://h5.yezi66.net:90/",
                        
                        "Accept-Language":"zh-CN,zh-Hans;q=0.9"
                    }
                    data_ydtid7 = f"token=eRgapHYX2w7jUVIF3cWzDpXV4+GFsa+ixBZ/DPfavN8bJjBWdkTR+X54OU+OFWnsv3598dJolYw0TAFd7nqtgd13u1yAJqgBRq1E4MIFVjPHGlg+4200VNwag2dgPT5p/FKW03J3dNZ5Wdk+HpP7i+m9uYgTIVTmUArZiXBJWi8=;phone_num={mobile};project_type=1;project_id={ydtyzid}"
                    r7 = requests.post(url=url_ydtid7, headers=headers_ydtid7, data=data_ydtid7)
                    #r7 = requests.get(url=url_ydtid7, headers=headers_ydtid7)
                    r77 = r7.text
                    print(r77)
        url_ydtc1 = f"https://eb.fsydservice.com/boutique_mall//ydtApp/park/getFeeForVisitor"
        headers_ydtc1 = {
            "Host":"eb.fsydservice.com",
            "Content-Type":"application/json",
            "Accept-Encoding":"gzip, deflate, br",
            "Connection":"keep-alive",
            "Accept":"*/*",
            "User-Agent":"Mozilla/5.0 (iPhone; CPU iPhone OS 17_3 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Mobile/15E148 Html5Plus/1.0 (Immersed/44) uni-app",
            "Authorization":yzm,
            
            "Accept-Language":"zh-CN,zh-Hans;q=0.9"
        }
        data_ydtc1 = {
            "carCode":chepai,
            "carNoColor":0
        }
        r1 = requests.post(url=url_ydtc1, headers=headers_ydtc1, json=data_ydtc1)
        #r1 = requests.get(url=url_ydtc1, headers=headers_ydtc1)
        r11 = r1.text
        r11 = r11.strip("\\")
        print(r11)
        dz = re.findall('(?<=parkName\":\").*?(?=\")',r11)
        if dz == []:
            with open(rz100, "a", encoding="utf-8") as file:
                file.write(f"{ptmc}\n车牌号：{chepai}{r11}\n\n")
        else:
            dz1 = dz[0]
            dz = dz[1]
            sj = re.findall('(?<=enterDate\":\").*?(?=\")',r11)
            xz = re.findall('(?<=carChargeTypeStr\":\").*?(?=\")',r11)
            zp = re.findall('(?<=carImage\":\").*?(?=\")',r11)
            if sj == []:
                sj = "时间未知"
            else:
                sj = sj[0]
                sj1 = sj[0:10]
                sj2 = sj[11:19]
                sj = f"{sj1} {sj2}"       
            if zp == []:
                print
            else:
                zp = zp[0]
            if xz == []:
                print
            else:
                xz = xz[0]
            text = f"平台：{ptmc}\n车牌：{chepai}\n地址：{dz}===>{dz1}\n入场：{sj}\n性质：{xz}\n照片：{zp}\n\n"
            print(text)
            检测结果 = 发送检测(text, f"{ptmc}  {chepai}  {sj}")
            if 检测结果:
                print(检测结果)
            
    print(f"3 {ptmc}第{xhcs}遍运行结束,等待{xhjg}秒继续")
    time.sleep(xhjg)
  print(f"第 3 {ptmc}结束")

def xc4():
  xhcs = 0   #循环次数
  xhjg = xhjg1 * 60#设置分钟数
  ymhlhs = 0  #云盟互联ID起步点数
  for i in range(xhzs):  #循环次数设置
    xhcs = xhcs + 1
    for chepai in 列表车牌:
        chepai1 = urllib.parse.quote(chepai)
        #a=random.randrange(1,3)
        #time.sleep(a)#强制等待
        with open(TZrz0, "r", encoding="utf-8") as tzrz:
            tzrz = tzrz.readlines()[-1].strip()
            if tzrz == "停止":
                sys.exit()#停止运行
            while tzrz == "暂停":
                time.sleep(60)
                with open(TZrz0, "r", encoding="utf-8") as tzrz:
                    tzrz = tzrz.readlines()[-1].strip()
        a=random.randrange(5,10)
        #print(f"等待{a}秒")
        time.sleep(a) #等待随机5-10秒一个
        sj0 = (int(time.mktime(time.localtime(time.time()))))
        #sj13=random.randrange(100,333)
        #sj0 = f"{sj0}{sj13}"  #13位时间戳
######     云盟互联        ######
        ptmc = "004"
        if ymhlhs == ymhlids:
          ymhlhs = 0  #验证码行数恢复初始值
        """
        with open("ymhlyzm.txt", "r", encoding="utf-8") as f:
          lines = f.readlines()
          ymhlyzm = lines[ymhlhs]
          ymhlyzm1 = ymhlyzm.strip()  
          ymhlhs = ymhlhs + 1  #验证码行数加1
        """
        ymhlyzm = [
            "userno=viJHdtYndJKb2QDZEuM8Ytq/cR46vLNCLGKJXosPi5I=;",
            "userno=vKSorVIQgEUuLI9VzopYwFODjUVwUpmVYp%2BRPLHXDz8=;",
            "userno=C0mZUk8HCbObz%2BU9DdHiG0q15PlA/%2BEnieVGceWhjpE=;",
        ]
        ymhlyzm1 = ymhlyzm[ymhlhs]
        ymhlhs = ymhlhs + 1  #验证码行数加1
        suiji = random.randrange(3331110120012010,7777779879898798)#16位随机数字
        url_yunmenghl4 = f"https://wxs.ymiot.net/user/Cars?t=0.{suiji}"
        headers_yunmenghl4 = {
            "Host":"wxs.ymiot.net",
            "Connection":"keep-alive",
            
            "content-type":"application/json",
            "cookie":ymhlyzm1,
            "Accept-Encoding":"gzip,compress,br,deflate",
            "User-Agent":"Mozilla/5.0 (iPhone; CPU iPhone OS 17_3 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Mobile/15E148 MicroMessenger/8.0.49(0x18003137) NetType/4G Language/zh_CN",
            "Referer":"https://servicewechat.com/wxbe95c07ce55f4f43/53/page-frame.html"
        }
        data_yunmenghl4 = {
              
        }
        try:
            r4 = requests.post(url=url_yunmenghl4, headers=headers_yunmenghl4, json=data_yunmenghl4)
          #r4 = requests.get(url=url_yunmenghl4, headers=headers_yunmenghl4)
            r4.raise_for_status()
        except:
            print(f"\n请求异常：{chepai}  {ptmc}\n")
        else:
          r44 = r4.text
           #\u8F66\u724C 转换文字代码(\u8F66\u724C 车牌)
          r44 = r44.encode().decode('unicode_escape')
        #print(r44)
          user_No = re.findall('(?<=user_No\":\").*?(?=\")',r44)
          if user_No ==[]:
              print
          else:
              user_No = user_No[0]
          car_CarNo = re.findall('(?<=car_CarNo\":\").*?(?=\")',r44)
          if car_CarNo == []:
              print
          else:
            car_CarNo = car_CarNo[0]
            a=random.randrange(3,5)
            time.sleep(a)
            suiji = random.randrange(3331110120012010,7777779879898798)#16位随机数字
            url_yunmenghl5 = f"https://wxs.ymiot.net/user/UnBind?t=0.{suiji}"
            headers_yunmenghl5 = {
              "Host":"wxs.ymiot.net",
              "Connection":"keep-alive",
              
              "content-type":"application/json",
              "cookie":ymhlyzm1,
              "Accept-Encoding":"gzip,compress,br,deflate",
              "User-Agent":"Mozilla/5.0 (iPhone; CPU iPhone OS 17_3 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Mobile/15E148 MicroMessenger/8.0.49(0x18003137) NetType/4G Language/zh_CN",
              "Referer":"https://servicewechat.com/wxbe95c07ce55f4f43/53/page-frame.html"
            }
            data_yunmenghl5 = {
              "carno":car_CarNo,
              "userno":user_No
            }
            try:
                r5 = requests.post(url=url_yunmenghl5, headers=headers_yunmenghl5, json=data_yunmenghl5)
          #r5 = requests.get(url=url_yunmenghl5, headers=headers_yunmenghl5)
                r5.raise_for_status()
            except:
                print(f"\n请求异常：{chepai}  {ptmc}\n")
            else:
              r55 = r5.text
           #\u8F66\u724C 转换文字代码(\u8F66\u724C 车牌)
              r55 = r55.encode().decode('unicode_escape')
            #print("第一遍",r55)
              dz = re.findall('(?<=message\":\").*?(?=\")',r55)
              if dz == []:
                  print
              else:
                  dz = dz[0]
              if dz == "解绑成功":
                  print
              else:
                  text = f"=云盟互联{chepai}{dz}"
                  问题结果 = 发送问题(text)
                  if 问题结果:
                      print(问题结果)
        a=random.randrange(3,5)
        time.sleep(a)
        suiji = random.randrange(3331110120012010,7777779879898798)#16位随机数字
        url_yunmenghl1 = f"https://wxs.ymiot.net/user/Bind?t=0.{suiji}"
        headers_yunmenghl1 = {
            "Host":"wxs.ymiot.net",
            "Connection":"keep-alive",
            
            "content-type":"application/json",
            "cookie":ymhlyzm1,
            "Accept-Encoding":"gzip,compress,br,deflate",
            "User-Agent":"Mozilla/5.0 (iPhone; CPU iPhone OS 17_3 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Mobile/15E148 MicroMessenger/8.0.49(0x18003137) NetType/4G Language/zh_CN",
            "Referer":"https://servicewechat.com/wxbe95c07ce55f4f43/53/page-frame.html"
        }
        data_yunmenghl1 = {
            "carno":chepai,
            "coveruser":"",
            "verify":""
        }
        try:
            r1 = requests.post(url=url_yunmenghl1, headers=headers_yunmenghl1, json=data_yunmenghl1)
        #r1 = requests.get(url=url_yunmenghl1, headers=headers_yunmenghl1)
            r1.raise_for_status()
        except:
            print(f"\n请求异常：{chepai}  {ptmc}\n")
        else:
          r11 = r1.text
          r11 = r11.encode().decode('unicode_escape')
          dz = re.findall('(?<=message\":\").*?(?=\")',r11)
          #print(r11)
          if dz == []:
            print
          else:
            dz = dz[0]
            #\u8F66\u724C 转换文字代码(\u8F66\u724C 车牌)
          if dz == "车牌已被其他用户绑定":
              with open(rz100, "a", encoding="utf-8") as file:
                  file.write(f"{ptmc}\n车牌号：{chepai}{r11}\n\n")
              print(ptmc,chepai,dz)
          else:
            if dz == "绑定成功":
              a=random.randrange(3,6)
              time.sleep(a)
              suiji = random.randrange(3331110120012010,7777779879898798)#16位随机数字
              url_yunmenghl2 = f"https://wxs.ymiot.net/User/OrderList?reserve=true&t=0.45725286310420665"
              headers_yunmenghl2 = {
                  "Host":"wxs.ymiot.net",
                  "Connection":"keep-alive",
                  
                  "content-type":"application/json",
                  "cookie":ymhlyzm1,
                  "Accept-Encoding":"gzip,compress,br,deflate",
                  "User-Agent":"Mozilla/5.0 (iPhone; CPU iPhone OS 17_3 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Mobile/15E148 MicroMessenger/8.0.49(0x18003137) NetType/4G Language/zh_CN",
                  "Referer":"https://servicewechat.com/wxbe95c07ce55f4f43/53/page-frame.html"
              }
              data_yunmenghl2 = {
              }
              try:
                  r2 = requests.post(url=url_yunmenghl2, headers=headers_yunmenghl2, json=data_yunmenghl2)
                  #r2 = requests.get(url=url_yunmenghl2, headers=headers_yunmenghl2)
                  r2.raise_for_status()
              except:
                  print(f"\n请求异常：{chepai}  {ptmc}\n")
              else:
                r22 = r2.text
                 #\u8F66\u724C 转换文字代码(\u8F66\u724C 车牌)
                r22 = r22.encode().decode('unicode_escape')
                #print(r22)
                dz = re.findall('(?<=parking_Name\":\").*?(?=\")',r22)
                if dz == []:
                    with open(rz100, "a", encoding="utf-8") as file:
                        file.write(f"{ptmc}-车牌：{chepai}=={r22}\n\n")
                else:
                  dz = dz[0]
                  dz1 = re.findall('(?<=parking_Add\":\").*?(?=\")',r22)
                  sj = re.findall('(?<=parkOrder_EnterTime\":\").*?(?=\")',r22)
                  xz = re.findall('(?<=parkOrder_CarType_Name_head\":\").*?(?=\")',r22)
                  if dz1 == []:
                    print
                  else:
                    dz1 = dz1[0]
                  if sj == []:
                    sj ="时间未知"
                  else:
                    sj = sj[0]
                  if xz == []:
                    print
                  else:
                    xz = xz[0]
                  text = f"平台：{ptmc}临时停车\n车牌：{chepai}\n地址：{dz}\n地址：{dz1}\n入场：{sj}\n性质：{xz}\n"
                  print(text)
                  检测结果 = 发送检测(text, f"{ptmc}  {chepai}  {sj}")
                  if 检测结果:
                      print(检测结果)
                  
              a=random.randrange(3,6)
              time.sleep(a)
              suiji = random.randrange(3331110120012010,7777779879898798)#16位随机数字
              url_yunmenghl3 = f"https://wxs.ymiot.net/User/Month?t=0.{suiji}"
              headers_yunmenghl3 = {
                "Host":"wxs.ymiot.net",
                "Connection":"keep-alive",
                
                "content-type":"application/json",
                "cookie":ymhlyzm1,
                "Accept-Encoding":"gzip,compress,br,deflate",
                "User-Agent":"Mozilla/5.0 (iPhone; CPU iPhone OS 17_3 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Mobile/15E148 MicroMessenger/8.0.49(0x18003137) NetType/4G Language/zh_CN",
                "Referer":"https://servicewechat.com/wxbe95c07ce55f4f43/53/page-frame.html"
              }
              data_yunmenghl3 = {
              }
              try:
                r3 = requests.post(url=url_yunmenghl3, headers=headers_yunmenghl3, json=data_yunmenghl3)
                #r3 = requests.get(url=url_yunmenghl3, headers=headers_yunmenghl3)
                r3.raise_for_status()
              except:
                print(f"\n请求异常：{chepai}  {ptmc}\n")
              else:
                r33 = r3.text
              #\u8F66\u724C 转换文字代码(\u8F66\u724C 车牌)
                r33 = r33.encode().decode('unicode_escape')
              #print(r33)
                dz = re.findall('(?<=parking_Name\":\").*?(?=\")',r33)
                if dz == []:
                  print
                else:
                  dz = dz[0]
                  dz1 = re.findall('(?<=parking_Add\":\").*?(?=\")',r33)
                  sj = re.findall('(?<=carSpace_IusseTime\":\").*?(?=\")',r33)
                  xz = re.findall('(?<=carType_Name\":\").*?(?=\")',r33)
                  lk = re.findall('(?<=carSpace_EndTime\":\").*?(?=\")',r33)
                  sjh = re.findall('(?<=carSpace_Phone\":\").*?(?=\")',r33)
                  if dz1 == []:
                    print
                  else:
                    dz1 = dz1[0]
                  if sj == []:
                    sj ="时间未知"
                  else:
                    sj = sj[0]
                  if xz == []:
                    print
                  else:
                    xz = xz[0]
                  if lk != []:
                    lk = lk[0]
                  if sjh != []:
                    sjh = sjh[0]
                  text = f"平台：{ptmc}=月租车\n车牌：{chepai}\n地址：{dz}\n地址：{dz1}\n入场：{sj}\n性质：{xz}\n到期：{lk}\n手机号：{sjh}\n\n"
                  print(text)
                  检测结果 = 发送检测(text, f"{ptmc}  {chepai}  {sj}")
                  if 检测结果:
                    print(检测结果)
                  
              a=random.randrange(4,8)
              time.sleep(a)
              suiji = random.randrange(3331110120012010,7777779879898798)#16位随机数字
              url_yunmenghl4 = f"https://wxs.ymiot.net/user/Cars?t=0.{suiji}"
              headers_yunmenghl4 = {
                "Host":"wxs.ymiot.net",
                "Connection":"keep-alive",
                
                "content-type":"application/json",
                "cookie":ymhlyzm1,
                "Accept-Encoding":"gzip,compress,br,deflate",
                "User-Agent":"Mozilla/5.0 (iPhone; CPU iPhone OS 17_3 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Mobile/15E148 MicroMessenger/8.0.49(0x18003137) NetType/4G Language/zh_CN",
                "Referer":"https://servicewechat.com/wxbe95c07ce55f4f43/53/page-frame.html"
              }
              data_yunmenghl4 = {
              
              }
              try:
                r4 = requests.post(url=url_yunmenghl4, headers=headers_yunmenghl4, json=data_yunmenghl4)
                #r4 = requests.get(url=url_yunmenghl4, headers=headers_yunmenghl4)
                r4.raise_for_status()
              except:
                print(f"\n请求异常：{chepai}  {ptmc}\n")
              else:
                r44 = r4.text
                #\u8F66\u724C 转换文字代码(\u8F66\u724C 车牌)
                r44 = r44.encode().decode('unicode_escape')
                #print(r44)
                user_No = re.findall('(?<=user_No\":\").*?(?=\")',r44)
                if user_No ==[]:
                  print
                else:
                  user_No = user_No[0]
                  time.sleep(a)
                  suiji = random.randrange(3331110120012010,7777779879898798)#16位随机数字
                  url_yunmenghl5 = f"https://wxs.ymiot.net/user/UnBind?t=0.{suiji}"
                  headers_yunmenghl5 = {
                    "Host":"wxs.ymiot.net",
                    "Connection":"keep-alive",
                    
                    "content-type":"application/json",
                    "cookie":ymhlyzm1,
                    "Accept-Encoding":"gzip,compress,br,deflate",
                    "User-Agent":"Mozilla/5.0 (iPhone; CPU iPhone OS 17_3 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Mobile/15E148 MicroMessenger/8.0.49(0x18003137) NetType/4G Language/zh_CN",
                    "Referer":"https://servicewechat.com/wxbe95c07ce55f4f43/53/page-frame.html"
                  }
                  data_yunmenghl5 = {
                    "carno":chepai,
                    "userno":user_No
                  }
                  try:
                    r5 = requests.post(url=url_yunmenghl5, headers=headers_yunmenghl5, json=data_yunmenghl5)
                    #r5 = requests.get(url=url_yunmenghl5, headers=headers_yunmenghl5)
                    r5.raise_for_status()
                  except:
                    print(f"\n请求异常：{chepai}  {ptmc}\n")
                  else:
                    r55 = r5.text
                #\u8F66\u724C 转换文字代码(\u8F66\u724C 车牌)
                    r55 = r55.encode().decode('unicode_escape')
                #print("第二次",r55)
                    dz = re.findall('(?<=message\":\").*?(?=\")',r55)
                    if dz == []:
                      print
                    else:
                      dz = dz[0]
                    if dz == "解绑成功":
                      print
                    else:
                      text = f"=云盟互联{chepai}解绑失败第{ymhlhs}&content=云盟互联{chepai}解绑失败第{ymhlhs}账号{dz}"
                      问题结果 = 发送问题(text)
                      if 问题结果:
                          print(问题结果)
            else:
              dz = re.findall('(?<=html lang=").*?(?=\")',r11)
              if dz == []:
                  print
              else:
                dz = dz[0]
                if dz == "zh-cn":
                    text = f"云盟互联{chepai} {dz} 该辟废了"
                    问题结果 = 发送问题(text)
                    if 问题结果:
                        print(问题结果)
                    sys.exit()
    print(f"4{ptmc}第{xhcs}遍运行结束,等待{xhjg}秒继续")
    time.sleep(xhjg)
  print(f"第 4 {ptmc}结束")

def xc5():
  xhcs = 0   #循环次数
  xhjg = xhjg1 * 60#设置分钟数
  for i in range(xhzs):  #循环次数设置
    xhcs = xhcs + 1
    for chepai in 列表车牌:
        chepai1 = urllib.parse.quote(chepai)
        #a=random.randrange(1,3)
        #time.sleep(a)#强制等待
        with open(TZrz0, "r", encoding="utf-8") as tzrz:
            tzrz = tzrz.readlines()[-1].strip()
            if tzrz == "停止":
                sys.exit()#停止运行
            while tzrz == "暂停":
                time.sleep(60)
                with open(TZrz0, "r", encoding="utf-8") as tzrz:
                    tzrz = tzrz.readlines()[-1].strip()
        a=random.randrange(20,30)
        #print(f"等待{a}秒")
        time.sleep(a) #等待随机5-10秒一个
        sj0 = (int(time.mktime(time.localtime(time.time()))))
        sj13=random.randrange(100,333)
        sj0 = f"{sj0}{sj13}"  #13位时间戳
######     泊时易        ######
        
        ptmc = "005"
        """
        bsytoken = "oInGQwecpp29tnCWHnTqPmFHhTHs"
        #1绑定
        true = "true"
        #2查询id
        url_bsytc2 = f"https://service-m.boshiyi.com/api/ws/myCarList"
        headers_bsytc2 = {
            "Host":"service-m.boshiyi.com",
            "Accept":"application/json, text/plain, */*",
            "X-Requested-With":sj0,
            "Sec-Fetch-Site":"same-site",
            "X-Token":bsytoken,
            "Accept-Language":"zh-CN,zh-Hans;q=0.9",
            "Sec-Fetch-Mode":"cors",
            "Accept-Encoding":"gzip, deflate, br",
            "Origin":"https://m.boshiyi.com",
            
            "User-Agent":"Mozilla/5.0 (iPhone; CPU iPhone OS 17_3 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Mobile/15E148 MicroMessenger/8.0.49(0x18003112) NetType/WIFI Language/zh_CN",
            "Referer":"https://m.boshiyi.com/",
            "Connection":"keep-alive",
            "Content-Type":"application/json;charset=utf-8",
            "Sec-Fetch-Dest":"empty"
        }
        data_bsytc2 = {
            "remote":true
        }
        try:
            r2 = requests.post(url=url_bsytc2, headers=headers_bsytc2, json=data_bsytc2)
          #r2 = requests.get(url=url_bsytc2, headers=headers_bsytc2)
            r2.raise_for_status()
        except:
            print(f"\n请求异常：{chepai}  {ptmc} \n{r2.text}\n")
        else:
          r22 = r2.text
          #print(r22)
          id = re.findall('(?<="id" : ).*?(?=\,)',r22)
          if id == []:
            print
          else:
            id = id[0]
            #4删除车牌
            a=random.randrange(3,5)
            time.sleep(a)
            url_bsytc4 = f"https://service-m.boshiyi.com/api/ws/customerPlateNumberDelete"
            headers_bsytc4 = {
              "Host":"service-m.boshiyi.com",
              "Accept":"application/json, text/plain, */*",
              "X-Requested-With":sj0,
              "Sec-Fetch-Site":"same-site",
              "X-Token":bsytoken,
              "Accept-Language":"zh-CN,zh-Hans;q=0.9",
              "Sec-Fetch-Mode":"cors",
              "Accept-Encoding":"gzip, deflate, br",
              "Origin":"https://m.boshiyi.com",
              
              "User-Agent":"Mozilla/5.0 (iPhone; CPU iPhone OS 17_3 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Mobile/15E148 MicroMessenger/8.0.49(0x18003112) NetType/WIFI Language/zh_CN",
              "Referer":"https://m.boshiyi.com/",
              "Connection":"keep-alive",
              "Content-Type":"application/json;charset=utf-8",
              "Sec-Fetch-Dest":"empty"
            }
            data_bsytc4 = {"id":id,"dropToast":true}
            try:
                r4 = requests.post(url=url_bsytc4, headers=headers_bsytc4, json=data_bsytc4)
                #r4 = requests.get(url=url_bsytc4, headers=headers_bsytc4)
                r4.raise_for_status()
            except:
                print(f"\n请求异常：{chepai}  {ptmc}\n")
            else:
              r44 = r4.text
              #print(r44)
        #1绑定车牌
        a=random.randrange(3,5)
        time.sleep(a) #等待随机5-10秒一个
        url_bsytc1 = f"https://service-m.boshiyi.com/api/ws/customerPlateNumberAdd"
        headers_bsytc1 = {
            "Host":"service-m.boshiyi.com",
            "Accept":"application/json, text/plain, */*",
            "X-Requested-With":sj0,
            "Sec-Fetch-Site":"same-site",
            "X-Token":bsytoken,
            "Accept-Language":"zh-CN,zh-Hans;q=0.9",
            "Sec-Fetch-Mode":"cors",
            "Accept-Encoding":"gzip, deflate, br",
            "Origin":"https://m.boshiyi.com",
            
            "User-Agent":"Mozilla/5.0 (iPhone; CPU iPhone OS 17_3 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Mobile/15E148 MicroMessenger/8.0.49(0x18003112) NetType/WIFI Language/zh_CN",
            "Referer":"https://m.boshiyi.com/",
            "Connection":"keep-alive",
            "Content-Type":"application/json;charset=utf-8",
            "Sec-Fetch-Dest":"empty"
        }
        data_bsytc1 = {
            "plateNumber":chepai,
            "dropToast":true
        }
        try:
            r1 = requests.post(url=url_bsytc1, headers=headers_bsytc1, json=data_bsytc1)
            #r1 = requests.get(url=url_bsytc1, headers=headers_bsytc1)
            r1.raise_for_status()
        except:
            print(f"\n请求异常：{chepai}  {ptmc}\n")
        else:
          r11 = r1.text
          #print(r11)
          #responseMessage = re.findall('(?<=responseMessage\":\").*?(?=\")',r11)
          msg = re.findall('(?<=responseMessage" : ").*?(?=\")',r11)
          if msg == []:
              print
          else:
              msg = msg[0]
          if msg == "处理成功":
            #查询订单
            a=random.randrange(3,5)
            time.sleep(a)
            url_bsytc3 = f"https://service-m.boshiyi.com/api/ws/isParkingRecords"
            headers_bsytc3 = {
              "Host":"service-m.boshiyi.com",
              "Accept":"application/json, text/plain, */*",
              "X-Requested-With":sj0,
              "Sec-Fetch-Site":"same-site",
              "X-Token":bsytoken,
              "Accept-Language":"zh-CN,zh-Hans;q=0.9",
              "Sec-Fetch-Mode":"cors",
              "Accept-Encoding":"gzip, deflate, br",
              "Origin":"https://m.boshiyi.com",
              
              "User-Agent":"Mozilla/5.0 (iPhone; CPU iPhone OS 17_3 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Mobile/15E148 MicroMessenger/8.0.49(0x18003112) NetType/WIFI Language/zh_CN",
              "Referer":"https://m.boshiyi.com/",
              "Connection":"keep-alive",
              "Content-Type":"application/json;charset=utf-8",
              "Sec-Fetch-Dest":"empty"
            }
            data_bsytc3 = {
              "dropToast":true,
              "openId":bsytoken,
              "wxPublicId":"94",
              "source":"vpark",
              "platformType":"WXPAY"
            }
            try:
                r3 = requests.post(url=url_bsytc3, headers=headers_bsytc3, json=data_bsytc3)
                #r3 = requests.get(url=url_bsytc3, headers=headers_bsytc3)
                r3.raise_for_status()
            except:
                print(f"\n请求异常：{chepai}  {ptmc}\n")
            else:
              r33 = r3.text
              #print(r33)
              dz = re.findall('(?<="parkingLotName" : ").*?(?=\")',r33)
              if dz == []:
                  with open(rz100, "a", encoding="utf-8") as file:
                      file.write(f"{ptmc}-车牌：{chepai}=={r11}\n\n")
              else:
                dz = dz[0]
                sj = re.findall('(?<="inTime" : ").*?(?=\")',r33)
                if sj == []:
                    sj = "时间未知"
                else:
                    sj = sj[0]
                sjh = re.findall('(?<="servicePhone" : ").*?(?=\")',r33)
                if sjh == []:
                    print
                else:
                    sjh = sjh[0]
                text = f"平台：{ptmc}\n车牌：{chepai}\n地址：{dz}\n入场：{sj}\n手机号：{sjh}\n\n"
                print(text)
                检测结果 = 发送检测(text, f"{ptmc}  {chepai}  {sj}")
                if 检测结果:
                    print(检测结果)
                
          else:
            if msg == "该车辆已存在请不要重复添加":
              print
            else:
              if "本车牌已被" in msg:
                  print(f"发生错误❌绑定失败{ptmc}{chepai}\n\n内容是：{r11}")
              else:
                  text = f"={ptmc}~{chepai}~错误&content={ptmc}……车牌号{chepai}……{r11}"
                  问题结果 = 发送问题(text)
                  if 问题结果:
                      print(问题结果)
                  sys.exit()#停止运行
            """
    print(f"5{ptmc}第{xhcs}遍运行结束,等待{xhjg}秒继续")
    time.sleep(xhjg)
  print(f"第 5 {ptmc}结束")

def xc6():
  xhcs = 0   #循环次数
  xhjg = xhjg1 * 60#设置分钟数
  for i in range(xhzs):  #循环次数设置
    xhcs = xhcs + 1
    for chepai in 列表车牌:
        chepai1 = urllib.parse.quote(chepai)
        #a=random.randrange(1,3)
        #time.sleep(a)#强制等待
        with open(TZrz0, "r", encoding="utf-8") as tzrz:
            tzrz = tzrz.readlines()[-1].strip()
            if tzrz == "停止":
                sys.exit()#停止运行
            while tzrz == "暂停":
                time.sleep(60)
                with open(TZrz0, "r", encoding="utf-8") as tzrz:
                    tzrz = tzrz.readlines()[-1].strip()
        sj0 = (int(time.mktime(time.localtime(time.time()))))
        #sj13=random.randrange(100,333)
        #sj0 = f"{sj0}{sj13}"  #13位时间戳
######     中北驿停车        ######
        ptmc = "006"
        #查询绑定列表
        a=random.randrange(1,3)
        time.sleep(a) #随机等待5-10秒一个
        url_zbytc1 = f"https://m.scsonic.cn/api/u/app/listBindingCar"
        headers_zbytc1 = {
            "Host":"m.scsonic.cn",
            "Connection":"keep-alive",
            
            "content-type":"application/x-www-form-urlencoded",
            "pay_token":"",
            "Accept-Encoding":"gzip,compress,br,deflate",
            "User-Agent":"Mozilla/5.0 (iPhone; CPU iPhone OS 17_3 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Mobile/15E148 MicroMessenger/8.0.49(0x18003137) NetType/WIFI Language/zh_CN",
            "Referer":"https://servicewechat.com/wx24f94b523bd3af5d/28/page-frame.html"
        }
        data_zbytc1 = f"registrationId={zbytcyzm}&isAll=1"
        try:
            r1 = requests.post(url=url_zbytc1, headers=headers_zbytc1, data=data_zbytc1)
            #r1 = requests.get(url=url_zbytc1, headers=headers_zbytc1)
            r1.raise_for_status()
        except:
            print(f"\n请求异常：{chepai}  {ptmc} \n")
        else:
          r11 = r1.text
          #print(r11)
          id = re.findall('(?<=bindingId\":\").*?(?=\")',r11)
          if id == []:
              print
          else:
            id = id[0]
            #删除绑定
            a=random.randrange(1,3)
            time.sleep(a) #随机等待5-10秒一个
            url_zbytc2 = f"https://m.scsonic.cn/api/u/app/unBindingCar"
            headers_zbytc2 = {
                "Host":"m.scsonic.cn",
                "Connection":"keep-alive",
                
                "content-type":"application/x-www-form-urlencoded",
                "pay_token":"",
                "Accept-Encoding":"gzip,compress,br,deflate",
                "User-Agent":"Mozilla/5.0 (iPhone; CPU iPhone OS 17_3 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Mobile/15E148 MicroMessenger/8.0.49(0x18003137) NetType/WIFI Language/zh_CN",
                "Referer":"https://servicewechat.com/wx24f94b523bd3af5d/28/page-frame.html"
            }
            data_zbytc2 = f"bindingId={id}"
            try:
                r2 = requests.post(url=url_zbytc2, headers=headers_zbytc2, data=data_zbytc2)
                #r2 = requests.get(url=url_zbytc2, headers=headers_zbytc2)
                r2.raise_for_status()
            except:
                print(f"\n请求异常：{chepai}  {ptmc}\n")
            else:
              r22 = r2.text
              #print(r22)
          #绑定车辆
          a=random.randrange(1,3)
          time.sleep(a) #随机等待5-10秒一个
          url_zbytc3 = f"https://m.scsonic.cn/api/u/app/bindingCar"
          headers_zbytc3 = {
            "Host":"m.scsonic.cn",
            "Connection":"keep-alive",
            
            "content-type":"application/x-www-form-urlencoded",
            "pay_token":"",
            "Accept-Encoding":"gzip,compress,br,deflate",
            "User-Agent":"Mozilla/5.0 (iPhone; CPU iPhone OS 17_3 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Mobile/15E148 MicroMessenger/8.0.49(0x18003137) NetType/WIFI Language/zh_CN",
            "Referer":"https://servicewechat.com/wx24f94b523bd3af5d/28/page-frame.html"
          }
          data_zbytc3 = f"carLicense={chepai1}&registrationId={zbytcyzm}"
          try:
              r3 = requests.post(url=url_zbytc3, headers=headers_zbytc3, data=data_zbytc3)
              #r3 = requests.get(url=url_zbytc3, headers=headers_zbytc3)
              r2.raise_for_status()
          except:
              print(f"\n请求异常：{chepai}  {ptmc}\n")
          else:
            r33 = r3.text
            #print(r33)
            msg = re.findall('(?<=message\":\").*?(?=\")',r33)
            if msg == []:
                print
            else:
                msg = msg[0]
            if msg == "OK":
              time.sleep(a) #随机等待5-10秒一个
              url_zbytc4 = f"https://m.scsonic.cn/api/u/app/listUserCarBinding"
              headers_zbytc4 = {
                  "Host":"m.scsonic.cn",
                  "Connection":"keep-alive",
                  
                  "content-type":"application/x-www-form-urlencoded",
                  "pay_token":"",
                  "Accept-Encoding":"gzip,compress,br,deflate",
                  "User-Agent":"Mozilla/5.0 (iPhone; CPU iPhone OS 17_3 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Mobile/15E148 MicroMessenger/8.0.49(0x18003137) NetType/WIFI Language/zh_CN",
                  "Referer":"https://servicewechat.com/wx24f94b523bd3af5d/28/page-frame.html"
              }
              data_zbytc4 = f"registrationId={zbytcyzm}"
              try:
                  r4 = requests.post(url=url_zbytc4, headers=headers_zbytc4, data=data_zbytc4)
                  #r4 = requests.get(url=url_zbytc4, headers=headers_zbytc4)
                  r4.raise_for_status()
              except:
                  print(f"\n请求异常：{chepai}  {ptmc}\n")
              else:
                r44 = r4.text
                #print(r44)
                dz = re.findall('(?<=parkinglotName\":\").*?(?=\")',r44)
                if dz == []:
                    with open(rz100, "a", encoding="utf-8") as file:
                        file.write(f"{ptmc}-车牌：{chepai}=={r11}\n\n")
                else:
                    dz = dz[0]
                    inTime = re.findall(r'"entTime"\s*:\s*"([^"]+)"', r44)
                    inTime = inTime[0] if inTime else "未知时间"
                
                    text = f"平台：{ptmc}\n车牌：{chepai}\n地址：{dz}\n入场：{inTime}\n\n"
                    print(text)
                    检测结果 = 发送检测(text, f"{ptmc}  {chepai}  {inTime}")
                    if 检测结果:
                        print(检测结果)
            else:
                if msg == "该车牌已被用户绑定，如非本人操作，您可以提交资料进行认证找回":
                    print(f"{ptmc}\n{chepai}   {msg}")
                else:
                    if msg == "您已绑定该车牌。":
                        print
                    else:
                        print(f"中北驿停车\n{chepai}  {msg}")
                        问题结果 = 发送问题(text)
                        if 问题结果:
                            print(问题结果)
    print(f"6{ptmc}第{xhcs}遍运行结束,等待{xhjg}秒继续")
    time.sleep(xhjg)
  print(f"第 6 {ptmc}结束")

def xc7():
  xhcs = 0   #循环次数
  xhjg = xhjg1 * 60#设置分钟数
  for i in range(xhzs):  #循环次数设置
    xhcs = xhcs + 1
    for chepai in 列表车牌:
        chepai1 = urllib.parse.quote(chepai)
        #a=random.randrange(1,3)
        #time.sleep(a)#强制等待
        with open(TZrz0, "r", encoding="utf-8") as tzrz:
            tzrz = tzrz.readlines()[-1].strip()
            if tzrz == "停止":
                sys.exit()#停止运行
            while tzrz == "暂停":
                time.sleep(60)
                with open(TZrz0, "r", encoding="utf-8") as tzrz:
                    tzrz = tzrz.readlines()[-1].strip()
        a=random.randrange(5,20)
        #print(f"等待{a}秒")
        time.sleep(a) #等待随机5-10秒一个
        sj0 = (int(time.mktime(time.localtime(time.time()))))#时间戳
        sj13=random.randrange(100,333)#随礼3位数
        sj0 = f"{sj0}{sj13}"  #13位时间戳组合
######     城市停车服务        ######
        ptmc = "007"
        url_cstcfw1 = f"http://web.otcp.cn/boot/v2/queryAllInCar?plate={chepai1}&_={sj0}"
        headers_cstcfw1 = {
            "Host":"web.otcp.cn",
            "Content-Type":"application/x-www-form-urlencoded; charset=UTF-8",
            "Origin":"http://pay.otcp.cn",
            "Connection":"keep-alive",
            "Accept":"application/json, text/javascript, */*; q=0.01",
            "User-Agent":"Mozilla/5.0 (iPhone; CPU iPhone OS 17_3 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Mobile/15E148 MicroMessenger/8.0.49(0x18003112) NetType/WIFI Language/zh_CN",
            "Referer":"http://pay.otcp.cn/",
            "Accept-Language":"zh-CN,zh-Hans;q=0.9",
            "Accept-Encoding":"gzip, deflate"
        }
        #r1 = requests.post(url=url_cstcfw1, headers=headers_cstcfw1, json=data_cstcfw1)
        try:
            r1 = requests.get(url=url_cstcfw1, headers=headers_cstcfw1)
            r1.raise_for_status()
        except:
            print(f"\n请求异常：{chepai}  {ptmc}\n")
        else:
          r11 = r1.text
          #print("城市停车服务",r11)
          dz = re.findall('(?<=parkId\":).*?(?=\,)',r11)
          if dz == []:
              with open(rz100, "a", encoding="utf-8") as file:
                  file.write(f"{ptmc}-车牌：{chepai}=={r11}\n\n")
          else:
            a=random.randrange(3,5)
            time.sleep(a) #随机等待5-10秒一个
            dz = dz[0]
            url_cstcfw2 = f"http://pays.otcp.cn/common/query/parkOrAdInfo?parkId={dz}&type=2&_={sj0}"
            headers_cstcfw2 = {
              "Host":"pays.otcp.cn",
              "Content-Type":"application/x-www-form-urlencoded; charset=UTF-8",
              "Origin":"http://pay.otcp.cn",
              "Connection":"keep-alive",
              "Accept":"application/json, text/javascript, */*; q=0.01",
              "User-Agent":"Mozilla/5.0 (iPhone; CPU iPhone OS 17_3 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Mobile/15E148 MicroMessenger/8.0.49(0x18003112) NetType/WIFI Language/zh_CN",
              "Referer":"http://pay.otcp.cn/",
              "Accept-Language":"zh-CN,zh-Hans;q=0.9",
              "Accept-Encoding":"gzip, deflate"
            }
          #r2 = requests.post(url=url_cstcfw2, headers=headers_cstcfw2, json=data_cstcfw2)
            try:
                r2 = requests.get(url=url_cstcfw2, headers=headers_cstcfw2)
                r2.raise_for_status()
            except:
                print(f"\n请求异常：{chepai}  {ptmc}\n")
            else:
              r22 = r2.text
              sj = re.findall('(?<=inTime\":\").*?(?=\")',r11)
              if sj == []:
                sj = "时间未知"
              else:
                sj = sj[0]
              dz = re.findall('(?<=remark\":\").*?(?=\")',r22)
              if dz == []:
                print
              else:
                dz = dz[0]
              dz1 = re.findall('(?<=name\":\").*?(?=\")',r22)
              if dz1 == []:
                print
              else:
                dz1 = dz1[0]
              sjh = re.findall('(?<=phone\":\").*?(?=\")',r22)
              if sjh == []:
                print
              else:
                sjh = sjh[0]
              jd = re.findall('(?<=positionX\":).*?(?=\,)',r22)
              if jd == []:
                print
              else:
                jd = jd[0]
              wd = re.findall('(?<=positionY\":).*?(?=\,)',r22)
              if wd == []:
                print
              else:
                wd = wd[0]
              zp = re.findall('(?<=inPic\":\").*?(?=\")',r11)
              if zp == []:
                print
              else:
                zp = zp[0]
              text = f"平台：{ptmc}\n车牌：{chepai}\n地址：{dz}\n地址：{dz1}\n入场：{sj}\n手机号：{sjh}\n经纬度：{jd},{wd}\n照片：http://boot-park2.oss-cn-qingdao.aliyuncs.com{zp}\n\n"
              print(text)
              检测结果 = 发送检测(text, f"{ptmc}  {chepai}  {sj}")
              if 检测结果:
                  print(检测结果)
######       网址sz      ######
        ptmc = "网址sz"
        vehicle = chepai
        sj13 = str(int(time.time() * 1000))
        sign = hashlib.md5(f"{sj13}&4kmj7o5bxM3Tulhb".encode("utf-8")).hexdigest()
        url = f'http://payyt.szjksjd.cn/pay/v2/queryFee/plate/v1'
        headers = {
            'Host': 'payyt.szjksjd.cn',
            'Accept': 'application/json, text/javascript, */*; q=0.01',
            'X-Requested-With': 'XMLHttpRequest',
            'Accept-Language': 'zh-CN,zh-Hans;q=0.9',
            'Accept-Encoding': 'gzip, deflate',
            'Content-Type': 'application/json',
            'Origin': 'http://payyt.szjksjd.cn',
            'User-Agent': uatou[random.randrange(0,585)].strip(),
            'Connection': 'keep-alive',
            'Referer': 'http://payyt.szjksjd.cn/pay/h5/',
            #'Content-Length': '93',
            #'Cookie': 'JSESSIONID=uVacxCcZbQlrdXvJVf3V6KMDUgf77FRTiGcZvHbp; 66_sid=anbo_440300202212265809',
        }
        json = {
            "license":vehicle,
            "timestamp":sj13,
            "sign":sign
        }
        try:
            data = requests.post(url=url, headers=headers, json=json)
            data.raise_for_status()
        except:
            print(f"\n请求异常：网址sz")#{chepai}  {ptmc}\n")
        else:
            data = data.text
            #print(f"网址sz\n{vehicle}{data}")
            if "parkName" not in data:
                with open(rz100, "a", encoding="utf-8") as file:
                    file.write(f"{ptmc}-车牌：{chepai}=={data}\n\n")
            else:
                inTime = re.findall(r'"beginTime"\s*:\s*"([^"]+)"', data)
                parkName = re.findall(r'"parkName"\s*:\s*"([^"]+)"', data)
                stopTime = re.findall(r'"parkingTime"\s*:\s*"([^"]+)"', data)
                beizhu = re.findall(r'"payAmount"\s*:\s*([^,]+)', data)
                
                inTime = inTime[0] if inTime else "未知时间"
                parkName = parkName[0] if parkName else "未知车场"
                stopTime = stopTime[0] if stopTime else "未知停留"
                beizhu = f'{beizhu[0]}元' if beizhu else "未知备注"
                
                text = f"平台：{ptmc}\n车牌：{chepai}\n地址：{parkName}\n入场：{inTime}\n停留：{stopTime}\n备注：{beizhu}\n链接：http://payyt.szjksjd.cn/pay/h5/\n"
                print(text)
                检测结果 = 发送检测(text, f"{ptmc}  {chepai}  {inTime}")
                if 检测结果:
                    print(检测结果)
                
    print(f"7-2第{xhcs}遍运行结束,等待{xhjg}秒继续")
    time.sleep(xhjg)
  print(f"第7-2结束")

def xc8():
  
  xhcs = 0   #循环次数
  xhjg = xhjg1 * 60#设置分钟数
  for i in range(xhzs):  #循环次数设置
    xhcs = xhcs + 1
    for chepai in 列表车牌:
        chepai1 = urllib.parse.quote(chepai)
        #a=random.randrange(1,3)
        #time.sleep(a)#强制等待
        with open(TZrz0, "r", encoding="utf-8") as tzrz:
            tzrz = tzrz.readlines()[-1].strip()
            if tzrz == "停止":
                sys.exit()#停止运行
            while tzrz == "暂停":
                time.sleep(60)
                with open(TZrz0, "r", encoding="utf-8") as tzrz:
                    tzrz = tzrz.readlines()[-1].strip()
        sj10 = (int(time.mktime(time.localtime(time.time()))))#时间戳
        sj13=random.randrange(100,333)#随礼3位数
        sj13 = f"{sj10}{sj13}"  #13位时间戳组合
######     北京三旗百汇停车        ######
        #time.sleep(30) #随机等待5-10秒一个
        ptmc = "008"
        url_bjsqbh1 = f"https://www.sanqibaihuitingchechang.com/pms/action/mobile/listInRecordFuzzyEx?plateNo={chepai1}&time={sj13}"
        headers_bjsqbh1 = {
            "Host":"www.sanqibaihuitingchechang.com",
            "X-Requested-With":"XMLHttpRequest",
            "Sec-Fetch-Site":"same-origin",
            "Accept-Language":"zh-CN,zh-Hans;q=0.9",
            "Accept-Encoding":"gzip, deflate, br",
            "Sec-Fetch-Mode":"cors",
            "Accept":"application/json, text/plain, */*",
            #"Initial-Url":"https://www.sanqibaihuitingchechang.com/pms/carParkMobile/entrance?regionIndexCode=root000000&timestamp=1724258354915",
            "User-Agent":"Mozilla/5.0 (iPhone; CPU iPhone OS 17_6_1 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Mobile/15E148 MicroMessenger/8.0.49(0x18003112) NetType/WIFI Language/zh_CN",
            #"Referer":"https://www.sanqibaihuitingchechang.com/pms/carParkMobile/carpayment/search",
            "Connection":"keep-alive",
            #"Cookie":"JSESSIONID=YThiOTFmNzItNDc1OS00Y2ZkLWJkY2MtZmI4ZmE4ZGQxZTFk; REGION_ID=root000000; createTime=1724258354809; openid=op0sQ1TBogyeUsaqrekBcsAWXEOI; regionIndexCode=root000000",
            "Sec-Fetch-Dest":"empty"
        }
        #r1 = requests.post(url=url_bjsqbh1, headers=headers_bjsqbh1, json=data_bjsqbh1)
        try:
            r1 = requests.get(url=url_bjsqbh1, headers=headers_bjsqbh1)
            r1.raise_for_status()
        except:
            print(f"\n请求异常：{chepai}  {ptmc} \n")
        else:
          r11 = r1.text
          #print(r11)
          dz = re.findall('(?<=carNo\":\").*?(?=\")',r11)
          if dz == []:
            print
          else:
            dz = dz[0]
            if dz == chepai:
              zp = re.findall('(?<=carImageUri\":\").*?(?=\&)',r11)
              if zp == []:
                print
              else:
                zp = zp[0]
              sj = re.findall('(?<=createTime\":).*?(?=\,)',r11)
              if sj == []:
                sj = "时间未知"
              else:
                sj = sj[0]#获取时间戳  转换日期
                sj = sj[0:10]#十位时间戳
                sj = int(sj)#转化数字
                sj = datetime.datetime.fromtimestamp(sj)#转换日期
              text = f"平台：{ptmc}\n车牌：{chepai}\n入场：{sj}\n照片：{zp}\n\n"
              print(text)
              检测结果 = 发送检测(text, f"{ptmc}  {chepai}  {sj}")
              if 检测结果:
                  print(检测结果)
            else:
                with open(rz100, "a", encoding="utf-8") as file:
                    file.write(f"{ptmc}-车牌：{chepai}=={r11}\n\n")
        """
######       德立云      ######
        ptmc = "德立云"
        vehicle = chepai
        for 德立云城市 in 德立云列表:
            url = f'https://wx.deliyun.cn/apis/pay/park/findPlateNumPay?vr=26002011'
            headers = {
                'Host': 'wx.deliyun.cn',
                'Accept': 'application/json, text/javascript, */*; q=0.01',
                'X-Requested-With': 'XMLHttpRequest',
                'Accept-Language': 'zh-CN,zh-Hans;q=0.9',
                'Accept-Encoding': 'gzip, deflate, br',
                'Content-Type': 'application/x-www-form-urlencoded',
                'Origin': 'https://wx.deliyun.cn',
                'User-Agent': uatou[random.randrange(0,585)].strip(),
                'Connection': 'keep-alive',
                'Referer': f'https://wx.deliyun.cn/pay?i={德立云城市[0]}&p={urllib.parse.quote(vehicle)}&sf=1',
                #'Content-Length': '42',
                #'Cookie': 'inPlateNum=%25E7%25B2%25A4A88888; HMACCOUNT=B11786F9739B4BAB; Hm_lpvt_e22158e6b203065ac403b3469770a1d3=1744178758; Hm_lvt_e22158e6b203065ac403b3469770a1d3=1744178758',
            }
            data = f'k=&i={德立云城市[0]}&p={urllib.parse.quote(vehicle)}&ot=&pc=&cid=0'
            try:
                data = requests.post(url=url, headers=headers, data=data)
                data.raise_for_status()
            except:
                print(f"\n请求异常：德立云")#{chepai}  {ptmc}\n")
            else:
                data = data.text
                #print(f"德立云\n{vehicle}{data}")
                if "inTime" not in data:
                    with open(rz100, "a", encoding="utf-8") as file:
                        file.write(f"{ptmc}-车牌：{chepai}=={data}\n\n")
                else:
                    inTime = re.findall(r'"inTime"\s*:\s*"([^"]+)"', data)
                    parkName = re.findall(r'"unitName"\s*:\s*"([^"]+)"', data)
                    stopTime = re.findall(r'"outTime"\s*:\s*"([^"]+)"', data)
                    beizhu = re.findall(r'"plateNumPic"\s*:\s*"([^"]+)"', data)
                    
                    inTime = inTime[0] if inTime else "未知时间"
                    parkName = parkName[0] if parkName else "未知车场"
                    stopTime = stopTime[0] if stopTime else "未知停留"
                    beizhu = beizhu[0] if beizhu else "未知备注"
                    data = re.findall(r'"\s*:\s*"([^"]+)"', data)
                    parkName = f'{德立云城市[1]}-{德立云城市[2]}-{parkName}\n手机: {德立云城市[-1]}' if len(德立云城市) >= 4 else f'{德立云城市[1]}-{德立云城市[2]}-{parkName}' if len(德立云城市) == 3 else f'{德立云城市[1]}-{parkName}'
                        
                    text = f"平台：{ptmc}\n车牌：{chepai}\n地址：{parkName}\n入场：{inTime}\n停留：{stopTime}\n备注：{beizhu}\n\n全部记录：\n{data}\n"
                    print(text)
                    检测结果 = 发送检测(text, f"{ptmc}  {chepai}  {inTime}")
                    if 检测结果:
                        print(检测结果)
            
        """
        
    print(f"8-2第{xhcs}遍运行结束,等待{xhjg}秒继续")
    time.sleep(xhjg)
  print(f"第 8-2结束")

def xc9():
  
  xhcs = 0   #循环次数
  xhjg = xhjg1 * 60#设置分钟数
  for i in range(xhzs):  #循环次数设置
    xhcs = xhcs + 1
    for chepai in 列表车牌:
        chepai1 = urllib.parse.quote(chepai)
        #a=random.randrange(1,3)
        #time.sleep(a)#强制等待
        with open(TZrz0, "r", encoding="utf-8") as tzrz:
            tzrz = tzrz.readlines()[-1].strip()
            if tzrz == "停止":
                sys.exit()#停止运行
            while tzrz == "暂停":
                time.sleep(60)
                with open(TZrz0, "r", encoding="utf-8") as tzrz:
                    tzrz = tzrz.readlines()[-1].strip()
        
        #print(f"等待{a}秒")
        #time.sleep(60) #等待随机5-10秒一个
        sj10 = (int(time.mktime(time.localtime(time.time()))))#时间戳
        sj13=random.randrange(100,333)#随礼3位数
        sj13 = f"{sj10}{sj13}"  #13位时间戳组合
######     博思高智慧城市        ######
        ptmc = "009"
        url_bsgzh1 = f"https://ykt.bsgoal.net.cn/ParkPayment/ParkFee"
        headers_bsgzh1 = {
            "Host":"ykt.bsgoal.net.cn",
            "Accept":"text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
            "Sec-Fetch-Site":"same-origin",
            "Accept-Language":"zh-CN,zh-Hans;q=0.9",
            "Accept-Encoding":"gzip, deflate, br",
            "Sec-Fetch-Mode":"navigate",
            "Content-Type":"application/x-www-form-urlencoded",
            "Origin":"https://ykt.bsgoal.net.cn",
            "User-Agent":"Mozilla/5.0 (iPhone; CPU iPhone OS 17_6_1 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Mobile/15E148 MicroMessenger/8.0.49(0x18003112) NetType/WIFI Language/zh_CN",
            "Referer":"https://ykt.bsgoal.net.cn/ParkPayment/LicensePlatePayment?RemindMessage=%E9%9D%9E%E4%B8%B4%E5%81%9C%E7%BC%B4%E8%B4%B9%E8%BD%A6%E8%BE%86%E6%88%96%E6%89%BE%E4%B8%8D%E5%88%B0%E4%B8%B4%E5%81%9C%E5%85%A5%E5%9C%BA%E8%AE%B0%E5%BD%95",
            
            "Connection":"keep-alive",
            "Sec-Fetch-Dest":"document",
            "Cookie":f"BMAP_SECKEY=U6CBV99R6z4Tmd72jGEKTHVHHyN91e8Tid3qY4HURBOQi83hsOSXM0j71XP4o-AIJE2o5a9feo5hHFUqSUg3jsgxzbjgXRszpuLFjEEFiCIejrpt10zps5-sGPTw8HjGdiTzXi4s8jAaTeXC7SDVGXl3ZwDdBTrLffavoC4qHp0DAwhoNOukxrDBrJlAbbnYaMI0UW4jTP5tlFjbekkcnw; SECKEY_ABVK=U6CBV99R6z4Tmd72jGEKTHVHHyN91e8Tid3qY4HURBOFX98VTavgzJDiqCHPPK4XHPE5Ib6eAaRbEKEfcIDS9g%3D%3D; Hm_lpvt_03b34e59a7826026c1aebb0d98a96b60=1724326439; Hm_lvt_03b34e59a7826026c1aebb0d98a96b60=1724326423; SmartCityPlatform_UserDefault_PlateNo={chepai1}; HMACCOUNT=3F80FC30D2C1CC66; IntelligentParking_WeiXinOpenId=odvkywTEntM82B8bwSdGXdsPTTgc; ASP.NET_SessionId=tce5cjhvnqf0t0wjaizmvi4z"
        }
        data_bsgzh1 = f"licensePlate={chepai1}&lgc=0"
        try:
            r1 = requests.post(url=url_bsgzh1, headers=headers_bsgzh1, data=data_bsgzh1)
            #r1 = requests.get(url=url_bsgzh1, headers=headers_bsgzh1)
            r1.raise_for_status()
        except:
            print(f"\n请求异常：{chepai}  {ptmc} \n")
            sys.exit()#停止运行
        else:
          r11 = r1.text
          #print(r11)
          dz = re.findall('(?<=ParkingName" value=").*?(?=\")',r11)
          if dz == []:
              with open(rz100, "a", encoding="utf-8") as file:
                  file.write(f"{ptmc}-车牌：{chepai}=={r11}\n\n")
          else:
            dz = html.unescape(dz[0])
            
            sj = re.findall('(?<=EntranceTime" value=").*?(?=\")',r11)
            if sj == []:
                sj = "时间未知"
            else:
                sj = sj[0]
            je = re.findall('(?<=Amount" value=").*?(?=\.)',r11)
            if je == []:
                je = "未知金额"
            else:
                je = je[0]
                je = int(je)
                je = je / 100
            text = f"平台：{ptmc}\n车牌：{chepai}\n地址：{dz}\n入场：{sj}\n金额：{je}元\n\n"
            print(text)
            检测结果 = 发送检测(text, f"{ptmc}  {chepai}  {sj}")
            if 检测结果:
                print(检测结果)
        """
######       p云      ######
        ptmc = "p云"
        vehicle = chepai
        for p云城市 in p云列表:
            url = f'https://g.qtck.work/park-pay/park/getCarFeeV1'
            headers = {
                'Host': 'g.qtck.work',
                'Accept': 'application/json, text/javascript, */*; q=0.01',
                'Sec-Fetch-Site': 'same-site',
                'Accept-Language': 'zh-CN,zh-Hans;q=0.9',
                'Accept-Encoding': 'gzip, deflate, br',
                'Sec-Fetch-Mode': 'cors',
                'Content-Type': 'application/x-www-form-urlencoded; charset=UTF-8',
                'Origin': 'https://pay.qtck.work',
                'User-Agent': uatou[random.randrange(0,585)].strip(),
                'Referer': 'https://pay.qtck.work/',
                #'Content-Length': '34',
                'Connection': 'keep-alive',
                'Sec-Fetch-Dest': 'empty',
            }
            data = f'plate={urllib.parse.quote(vehicle)}&parkId={p云城市[0]}'
            try:
                data = requests.post(url=url, headers=headers, data=data)
                data.raise_for_status()
            except:
                print(f"\n请求异常：p云")
            else:
                data = data.text
                #print(f"p云\n{vehicle}{data}")
                if "inTime" not in data:
                    with open(rz100, "a", encoding="utf-8") as file:
                        file.write(f"{ptmc}-车牌：{chepai}=={data}\n\n")
                else:
                    inTime = re.findall(r'"inTime"\s*:\s*"([^"]+)"', data)
                    stopTime = re.findall(r'"stopTime"\s*:\s*"([^"]+)"', data)
                    beizhu = re.findall(r'"inPic"\s*:\s*"([^"]+)"', data)
                    parkName = re.findall(r'"garageName"\s*:\s*"([^"]+)"', data)
                    parkName = parkName[0] if parkName else "未知车场"
                        
                    inTime = inTime[0] if inTime else "未知时间"
                    stopTime = stopTime[0] if stopTime else "未知停留"
                    beizhu = beizhu[0] if beizhu else "未知备注"
                    data = re.findall(r'"\s*:\s*"([^"]+)"', data)
                    parkName = f'{p云城市[1]}-{p云城市[2]}-{parkName}\n手机: {p云城市[3]}\n经纬: {p云城市[-1]}' if len(p云城市) >= 5 else f'{p云城市[1]}-{p云城市[2]}-{parkName}\n经纬: {p云城市[-1]}' if len(p云城市) == 4 else f'{p云城市[1]}-{p云城市[2]}-{parkName}'
                        
                    text = f"平台：{ptmc}\n车牌：{chepai}\n地址：{parkName}\n入场：{inTime}\n停留：{stopTime}\n备注：{beizhu}\n\n全部记录：\n{data}\n链接：https://pay.qtck.work/park_input.html?parkId={p云城市[0]}\n"
                    print(text)
                    检测结果 = 发送检测(text, f"{ptmc}  {chepai}  {inTime}")
                    if 检测结果:
                        print(检测结果)
        """
    print(f"9-2第{xhcs}遍运行结束,等待{xhjg}秒继续")
    time.sleep(xhjg)
  print(f"第 9-2结束")


def xc10():
  xhcs = 0   #循环次数
  xhjg = xhjg1 * 60#设置分钟数
  for i in range(xhzs):  #循环次数设置
    xhcs = xhcs + 1
    for chepai in 列表车牌:
        chepai1 = urllib.parse.quote(chepai)
        #a=random.randrange(1,3)
        #time.sleep(a)#强制等待
        with open(TZrz0, "r", encoding="utf-8") as tzrz:
            tzrz = tzrz.readlines()[-1].strip()
            if tzrz == "停止":
                sys.exit()#停止运行
            while tzrz == "暂停":
                time.sleep(60)
                with open(TZrz0, "r", encoding="utf-8") as tzrz:
                    tzrz = tzrz.readlines()[-1].strip()
        sj10 = (int(time.mktime(time.localtime(time.time())))) * 1000
        sj13=random.randrange(100,333)
        sj13 = f"{sj10}{sj13}"  #13位时间戳 
######     北京路边        ######
        ptmc = "1001"
        dqsj = time.strftime('%Y%m%d%H%M%S',time.localtime(time.time()))
        url_bjlb1 = f"https://www.bjetc.cn/superplatform/mhs/wap/readyPayOrderQry.chtml"
        headers_bjlb1 = {
            "Host":"www.bjetc.cn",
            "Accept":"application/json, text/plain, */*",
            "Authorization":"",
            "Sec-Fetch-Site":"same-origin",
            "Accept-Language":"zh-CN,zh-Hans;q=0.9",
            "Refresh":"",
            "Sec-Fetch-Mode":"cors",
            "Accept-Encoding":"gzip, deflate",
            "Origin":"https://www.bjetc.cn",
            "Referer":"https://www.bjetc.cn/superplatform/svipRoad/?userId=&mobileNo=&userNo=&token=&userName=&refreshToken=&openId=",
            
            "User-Agent":"Mozilla/5.0 (iPhone; CPU iPhone OS 18_1 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Mobile/15E148 MicroMessenger/8.0.49(0x18003121) NetType/WIFI Language/zh_CN miniProgram/wxdaf2abc3627e2543",
            "Connection":"keep-alive",
            "Content-Type":"application/json;charset=UTF-8",
            "Sec-Fetch-Dest":"empty",
            #"Cookie":"JSESSIONID=A41C6C3BC39207D77AAEA3150E970911; route=e9943cae8ea36ca66a9f4cebe2b1e28b"
        }
        data_bjlb1 = {
            "appReqId":"",
            "customId":"",
            "netServiceMer":"",
            "locationData":"",
            "enc_flg":"1",
            "v":"1.1",
            "req_url":"http://202.106.235.34/mca/stpay/SdkGetContent.xshtml",
            "appCnl":"official",
            "channel":"0",
            "characterSet":"02",
            "clientVer":"1",
            "contentId":"1",
            "contentTyp":"text/html",
            "deviceID":"00000000-0fe2-3e2d-0fe2-3e2d00000000",
            "deviceLanguage":"zh",
            "deviceMod":"RMX1931",
            "fingerData":"93FCA6F5B3314CE41E402EA5B2E85CFF",
            "infoVersion":"1.1",
            "ipAddress":"10.2.33.180",
            "networkTyp":"3",
            "opSys":"0",
            "opSysVer":"11",
            "plat":"0",
            "vehplateNo":"",
            "vehplateColorCode":"",
            "flag":"",
            "charset":"00",
            "is_sumpay_interface":"",
            "version":"1.0",
            "requestTime":dqsj,
            "service":"PayOrderQry",
            "pageNow":1,
            "pageSize":10,
            "licencePlate":chepai,
            "plateColor":"0"
        }
        try:
            r1 = requests.post(url=url_bjlb1, headers=headers_bjlb1, json=data_bjlb1)
            #r1 = requests.get(url=url_bjlb1, headers=headers_bjlb1)
            r1.raise_for_status()
        except:
            print(f"\n请求异常：{chepai}  {ptmc}\n")
        else:
            r11 = r1.text
            #print(r11)
            zxsj = re.findall('(?<=inTime\":\").*?(?=\")',r11)
            if zxsj == []:
                with open(rz100, "a", encoding="utf-8") as file:
                    file.write(f"{ptmc}-车牌：{chepai}=={r11}\n\n")
            else:
                sj1 = sorted(zxsj)
                sj1 = sj1[-1]
                dzsl = 0
                kb = []
                dz1 = re.findall('(?<=districtCode\":\").*?(?=\")',r11)
                tl1 = re.findall('(?<=outTime\":\").*?(?=\")',r11)
                for i in range(len(zxsj)):
                    dz = dz1[dzsl]
                    tl = tl1[dzsl]
                    sj = zxsj[dzsl]
                    if dz =="110101":
                        dz = "东城区"
                    if dz =="110102":
                        dz = "西城区"
                    if dz =="110105":
                        dz = "朝阳区"
                    if dz =="110106":
                        dz = "丰台区"
                    if dz =="110107":
                        dz = "石景山区"
                    if dz =="110108":
                        dz = "海淀区"
                    if dz =="110109":
                        dz = "门头沟区"
                    if dz =="110111":
                        dz = "房山区"
                    if dz =="110112":
                        dz = "通州区"
                    if dz =="110113":
                        dz = "顺义区"
                    if dz =="110114":
                        dz = "昌平区"
                    if dz =="110115":
                        dz = "大兴区"
                    if dz =="110117":
                        dz = "平谷区"
                    if dz =="110228":
                        dz = "密云区"
                    if dz =="110229":
                        dz = "延庆区"
                    text = f"入场：{sj}\n离开：{tl}\n地址：{dz}"#"
                    kb.append(text)
                    dzsl = dzsl + 1
                kb = sorted(kb)
                dzsl = len(zxsj) - 1
                qbzhengti = ""
                for i in range(len(zxsj)):
                    zhengti = kb[dzsl]
                    qbzhengti = f"{qbzhengti}\n{zhengti}\n"
                    dzsl = dzsl - 1
                #print(kb[-1])
                #if "110" in qbzhengti:
                    #sys.exit()#停止运行
                sj =sj1
                text = f"平台：{ptmc}\n车牌：{chepai}{qbzhengti}\n\n"
                print(text)
                检测结果 = 发送检测(text, f"{ptmc}  {chepai}  {sj}")
                if 检测结果:
                    print(检测结果)
        sj0 = (int(time.mktime(time.localtime(time.time()))))
        #sj13=random.randrange(100,333)
        #sj0 = f"{sj0}{sj13}"  #13位时间戳
######      北京城市智慧停车云       ######
        ptmc = "1002"
        url_cszhtcy1 = f"http://www.uncitys.com/mvcapi/v1/h5/netpay/queryFee"
        headers_cszhtcy1 = {
            "Host":"www.uncitys.com",
            "Accept":"*/*",
            "Accept-Language":"zh-CN,zh-Hans;q=0.9",
            "Accept-Encoding":"gzip, deflate",
            "token":"",
            "Content-Type":"application/json",
            "Origin":"http://www.uncitys.com",
            "User-Agent":"Mozilla/5.0 (iPhone; CPU iPhone OS 17_3 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.3 Mobile/15E148 Safari/604.1",
            "Connection":"keep-alive",
            "Referer":"http://www.uncitys.com/h5/pages/road-payment/road-payment",
            
            #"Cookie":"JSESSIONID=21FEF9EA8666A01F9F84200A599DCC00"
        }
        data_cszhtcy1 = {
            "plateNo":chepai,
            "paySourceType":"8",
            "appId":"wx4e4d761361918a7c",
            "platformCode":"3665928201",
            "traceId":""
        }
        try:
            r1 = requests.post(url=url_cszhtcy1, headers=headers_cszhtcy1, json=data_cszhtcy1)
            #r1 = requests.get(url=url_cszhtcy1, headers=headers_cszhtcy1)
            r1.raise_for_status()
        except:
            print(f"\n请求异常：{chepai}  {ptmc} \n")
        else:
          r11 = r1.text
          dz = (re.findall(r"(?<=pname\":\").*?(?=\")", r11))
          if dz == []:
              with open(rz100, "a", encoding="utf-8") as file:
                  file.write(f"{ptmc}-车牌：{chepai}=={r11}\n\n")
          else:
            dz = dz[0]
            sj = re.findall('(?<=itime\":).*?(?=\,)',r11)
            zp = re.findall('(?<=url\":\").*?(?=\")',r11)
            if sj == []:
              sj ="时间未知"
            else:
              sj = sj[0]
              #输出年月日时分秒时间
              sj = int(sj)#字符串 转换数字 
              sj = datetime.datetime.fromtimestamp(sj)
            if zp == []:
              print
            else:
              zp = zp[0]
            text = f"平台：{ptmc}\n车牌：{chepai}\n地址：{dz}\n入场：{sj}\n照片：{zp}\n网址：http://www.uncitys.com/h5/pages/road-payment/road-payment\n\n"
            print(text)
            检测结果 = 发送检测(text, f"{ptmc}  {chepai}  {sj}")
            if 检测结果:
                print(检测结果)
            
        sj0 = (int(time.mktime(time.localtime(time.time()))))
        #sj13=random.randrange(100,333)
        #sj0 = f"{sj0}{sj13}"  #13位时间戳
######       北京云停车      ######
        ptmc = "1003"
        plate_color = "绿" if len(chepai) == 8 else "蓝"
        url_bjytc1 = f"https://pay.cparking.com/V1UnifiedPay/Search"
        headers_bjytc1 = {
            "Host":"pay.cparking.com",
            "Accept":"application/json, text/plain, */*",
            "Sec-Fetch-Site":"same-origin",
            "Accept-Language":"zh-CN,zh-Hans;q=0.9",
            "Accept-Encoding":"gzip, deflate, br",
            "Sec-Fetch-Mode":"cors",
            "Content-Type":"application/json;charset=utf-8",
            "Origin":"https://pay.cparking.com",
            "User-Agent":"Mozilla/5.0 (iPhone; CPU iPhone OS 17_3 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Mobile/15E148 MicroMessenger/8.0.49(0x18003137) NetType/4G Language/zh_CN",
            #"Referer":"https://pay.cparking.com/p1?code=021zoGFa12DTKH0Q0rIa1CBJ3k4zoGFx&state=36674fb7-49b4-4c5c-a274-3e7453c43b7b",
            
            "Connection":"keep-alive",
            "Sec-Fetch-Dest":"empty",
            "Cookie":"ASP.NET_SessionId=skylohc4upzkc3zfs0zyxgcp"
        }
        data_bjytc1 = {
            "plateNo":chepai,
            "plateColor":plate_color,
            "newNo":"true"
        }
        try:
            r1 = requests.post(url=url_bjytc1, headers=headers_bjytc1, json=data_bjytc1)
            #r1 = requests.get(url=url_bjytc1, headers=headers_bjytc1)
            r1.raise_for_status()
        except:
            print(f"\n请求异常：{chepai}  {ptmc} \n")
        else:
          r11 = r1.text
          dz = re.findall('(?<=Status\":\").*?(?=\")',r11)
          if dz == []:
              print
          else:
            dz = dz[0]
            if dz == "0":
                with open(rz100, "a", encoding="utf-8") as file:
                    file.write(f"{ptmc}-车牌：{chepai}=={r11}\n\n")
            else:
              url_bjytc2 = f"https://pay.cparking.com/V1UnifiedPay/Result"
              headers_bjytc2 = {
                "Host":"pay.cparking.com",
                "Sec-Fetch-Site":"same-origin",
                "Accept-Encoding":"gzip, deflate, br",
                "Cookie":"ASP.NET_SessionId=skylohc4upzkc3zfs0zyxgcp",
                "Connection":"keep-alive",
                "Sec-Fetch-Mode":"navigate",
                "Accept":"text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
                "User-Agent":"Mozilla/5.0 (iPhone; CPU iPhone OS 17_3 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Mobile/15E148 MicroMessenger/8.0.49(0x18003137) NetType/4G Language/zh_CN",
                #"Referer":"https://pay.cparking.com/p1?code=021zoGFa12DTKH0Q0rIa1CBJ3k4zoGFx&state=36674fb7-49b4-4c5c-a274-3e7453c43b7b",
                "Sec-Fetch-Dest":"document",
                "Accept-Language":"zh-CN,zh-Hans;q=0.9"
              }

            #r2 = requests.post(url=url_bjytc2, headers=headers_bjytc2, json=data_bjytc2)
              try:
                  r2 = requests.get(url=url_bjytc2, headers=headers_bjytc2)
                  r2.raise_for_status()
              except:
                  print(f"\n请求异常：{chepai}  {ptmc}\n")
              else:
                r22 = r2.text
                r22 = r22.replace(' ', "")
                r22 = r22.replace('\n', "")
            #print(r22)
                dz = re.findall('(?<=;">\r).*?(?=\r</div)',r22)
                sj = re.findall('(?<=style="text-align:left">\r<text>).*?(?=\</text)',r22)
                if dz == []:
                    dz = "多半是北京西站北广场P123"
                else:
                    dz = f'多半是北京西站北广场P123-{dz[0]}'
                if sj == []:
                    sj = "时间未知"
                else:
                    qb = sj
                    sj = qb[0]
                    tl = qb[1]
                text = f"平台：{ptmc}\n车牌：{chepai}\n地址：{dz}\n入场：{sj}\n停留：{tl}\n"
                print(text)
                检测结果 = 发送检测(text, f"{ptmc}  {chepai}  {sj}")
                if 检测结果:
                    print(检测结果)
                
    
        sj10 = (int(time.mktime(time.localtime(time.time()))))#时间戳
        sj13=random.randrange(100,333)#随礼3位数
        sj13 = f"{sj10}{sj13}"  #13位时间戳组合
######     中怡和胜        ######
        ptmc = "1004"
        url_zyhstc1 = f"http://public.juyng.com:9000/o/plate?plateNumber={chepai1}"
        headers_zyhstc1 = {
            "Host":"public.juyng.com:9000",
            "Origin":"http://public.juyng.com",
            "Accept-Encoding":"gzip, deflate",
            "Connection":"keep-alive",
            "Accept":"*/*",
            "User-Agent":"Mozilla/5.0 (iPhone; CPU iPhone OS 17_6_1 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Mobile/15E148 MicroMessenger/8.0.49(0x18003112) NetType/WIFI Language/zh_CN",
            "Accept-Language":"zh-CN,zh-Hans;q=0.9",
            "Referer":"http://public.juyng.com/",
            "token":zyhstcyzm
        }
        #r1 = requests.post(url=url_zyhstc1, headers=headers_zyhstc1, json=data_zyhstc1)
        try:
            r1 = requests.get(url=url_zyhstc1, headers=headers_zyhstc1)
            r1.raise_for_status()
        except:
            print(f"\n请求异常：{chepai}  {ptmc} \n")
        else:
          r11 = r1.text
          #print(r11)
          dz = re.findall('(?<=parkingName\":\").*?(?=\")',r11)
          if dz == []:
              with open(rz100, "a", encoding="utf-8") as file:
                  file.write(f"{ptmc}-车牌：{chepai}=={r11}\n\n")
          else:
            dz = dz[0]
            sj = re.findall('(?<=entryTime\":\").*?(?=\")',r11)
            if sj == []:
                sj = "时间未知"
            else:
                sj = sj[0]
            tl = re.findall('(?<=parkingTime\":\").*?(?=\")',r11)
            je = re.findall('(?<=realFee\":\").*?(?=\")',r11)
            if tl == []:
                print
            else:
                tl = tl[0]
            if je == []:
                je = "未知金额"
            else:
                je = je[0]
            text = f"平台：{ptmc}\n车牌：{chepai}\n地址：{dz}\n入场：{sj}\n停留：{tl}\n金额：{je}元\n\n"
            print(text)
            检测结果 = 发送检测(text, f"{ptmc}  {chepai}  {sj}")
            if 检测结果:
                print(检测结果)
            
    
        sj10 = (int(time.mktime(time.localtime(time.time()))))#时间戳
        sj13=random.randrange(100,333)#随礼3位数
        sj13 = f"{sj10}{sj13}"  #13位时间戳组合
        """
######      国安停车       ######
        ptmc = "1005"
        url_gatc1 = f"http://wx.gateway.cxyun.net.cn/ParkingPayment/CalculateParkingFee?licensePlate={chepai1}&parkingId="
        headers_gatc1 = {
            "Host":"wx.gateway.cxyun.net.cn",
            "Cookie":gatcyzm,
            "Connection":"keep-alive",
            "Upgrade-Insecure-Requests":"1",
            "Accept":"text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
            "User-Agent":"Mozilla/5.0 (iPhone; CPU iPhone OS 17_6_1 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Mobile/15E148 MicroMessenger/8.0.49(0x18003112) NetType/WIFI Language/zh_CN",
            #"Referer":"http://wx.gateway.cxyun.net.cn/ParkingPayment/LicensePlatePayment?menuEnter=True&companyId=1655455909491605506&showAdvert=True",
            "Accept-Language":"zh-CN,zh-Hans;q=0.9",
            "Accept-Encoding":"gzip, deflate"
        }
        #r1 = requests.post(url=url_gatc1, headers=headers_gatc1, json=data_gatc1)
        try:
            r1 = requests.get(url=url_gatc1, headers=headers_gatc1)
            r1.raise_for_status()
        except:
            print(f"\n请求异常：{chepai}  {ptmc} \n")
        else:
          r11 = r1.text
          #print(r11)
          dz = re.findall('(?<=PKName" value=").*?(?=\")',r11)
          if dz == []:
              with open(rz100, "a", encoding="utf-8") as file:
                  file.write(f"{ptmc}-车牌：{chepai}=={r11}\n\n")
          else:
            dz = dz[0]
            sj = re.findall('(?<=EntranceTime" value=").*?(?=\")',r11)
            if sj == []:
                sj = "时间未知"
            else:
                sj = sj[0]
            tl = re.findall('(?<=parkingTime\":\").*?(?=\")',r11)
            je = re.findall('(?<=Amount" value=").*?(?=\")',r11)
            if tl == []:
                tl = "时间未知"
            else:
                tl = tl[0]
            if je == []:
                je = "未知金额"
            else:
                je = je[0]
            text = f"平台：{ptmc}\n车牌：{chepai}\n地址：{dz}\n入场：{sj}\n金额：{je}元\n\n"
            print(text)
            检测结果 = 发送检测(text, f"{ptmc}  {chepai}  {sj}")
            if 检测结果:
                print(检测结果)
        """
######     国安月租        ######
        ptmc = "1005月租"
        sj10 = (int(time.mktime(time.localtime(time.time()))))
        time.sleep(random.randrange(1,3))#随机等待1-3秒一个
        url_国安月租 = f"http://wx.gateway.cxyun.net.cn/CardRenewal/PlateNoRenewal?plateNo={chepai1}"
        headers_国安月租 = {
            "Host":"wx.gateway.cxyun.net.cn",
            "Cookie":f"SERVERID=a34d644472ad3db38df2e118f518f283|{sj10}|{sj10+random.randrange(1,6)}; SmartSystem_WeiXinOpenId=oTaQR1F4dxYl6MxfQDvKKoEDKbic; SmartSystem_WeiXinUser_DefaultPlate={chepai1}; ASP.NET_SessionId=qqcovlijnyxytty1okgcnfei",
            "Connection":"keep-alive",
            "Upgrade-Insecure-Requests":"1",
            "Accept":"text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
            "User-Agent":uatou[random.randrange(0,585)].strip(),
            "Referer":"http://wx.gateway.cxyun.net.cn/CardRenewal/Index?openId=oTaQR1F4dxYl6MxfQDvKKoEDKbic&moduleid=3&cid=1655455909491605506",
            "Accept-Language":"zh-CN,zh-Hans;q=0.9",
            "Accept-Encoding":"gzip, deflate"
        }
        try:
            #r = requests.post(url=url_国安月租, headers=headers_国安月租, json=data_国安月租)
            r1 = requests.get(url=url_国安月租, headers=headers_国安月租)
            r1.raise_for_status()
        except:
            print(f"\n请求异常：国安月租")#{chepai}  {ptmc}\n")
        else:
            r11 = r1.text
            #print(f"国安月租\n{r}")
            r1.encoding = chardet.detect(r1.content)['encoding'] #requ
            html = r1.content.decode('utf-8')
            soup = BeautifulSoup(html, 'lxml')  #生成BeautifulSoup对象
            s2 = soup.find_all("p")  # 查找所有的span
            result = [span.get_text() for span in s2]
            result = [x.strip().strip('续期').strip('不支持手机').strip() for x in result if x.strip()]
            if len(result) >= 2:
                qb = ""
                for i in range(len(result)-1): #循环次数设置
                    qb = f"{qb}{result[i]}\n"
                if "超时" in qb:
                    print("国安月租登陆超时：\n"+qb)
                else:
                    text = f"平台：{ptmc}\n车牌：{chepai}\n全部记录：\n{qb}\n"
                    print(text)
                    检测结果 = 发送检测(text, f"{ptmc}  {chepai}  {result[1]}")
                    if 检测结果:
                        print(检测结果)
            else:
                #print("没有")
                with open(rz100, "a", encoding="utf-8") as file:
                    file.write(f"{ptmc}-车牌：{chepai}=={r11}\n\n")
            
        #a=random.randrange(5,10)
        #time.sleep(a)#随机等待5-10秒一个
        
            
    
        sj10 = (int(time.mktime(time.localtime(time.time()))))#时间戳
        sj13=random.randrange(100,333)#随礼3位数
        sj13 = f"{sj10}{sj13}"  #13位时间戳组合
######     首中停车        ######
        ptmc = "1007"
        ys = len(chepai)
        if ys == 7:
            ys = "蓝色"
        if ys == 8:
            ys = "绿色"
        url_sztc1 = f"https://webapi.tingniutech.com/webapi"
        headers_sztc1 = {
            "Host":"webapi.tingniutech.com",
            "Connection":"keep-alive",
            
            #"appId":"wx79a294b1faf462b1",
            #"Authorization":"eyJ0eXAiOiJqd3QiLCJhbGciOiJSUzI1NiJ9.eyJqdGkiOiJaamN5T0Rka05tUXRNREl3WkMwMFltVTBMVGhoT1dZdFlqVTVOR1l5TnpVd1kyUmwiLCJleHAiOjE3MjQyMTk2ODh9.dXX_3XKyHEn0zW1f4nZ3OnBJFRJPuoj-Xc0QP5o5ldA3OaDk4M-knhoewkvyCD7d49FNHElaqJCoGgkbFbIJGkkrYoA41CnLniTIFNxIfP_GSppYjUZG_H7a3x9Y8QXYKWcgciSzelU5bnG_DSCbVExhe2XsuRPddzcur-0UhvA0vppA9SaYRocbp4VrX1i_oFgiWYlQqQAMSNSsv529Bem8hcL5-dCZ8G0f2CWoSRbGkIerB-AyWtJBHy_nVeyC-4_gylH0j2eMyYpFJXSBOKpeB8PXPxxfEMTtXAeYVoVcEEW8Vvu7-C9gKsSJlpDoOk_5vz9Tldwx3YdgGEdsJw",
            "content-type":"application/json",
            "Accept-Encoding":"gzip,compress,br,deflate",
            "User-Agent":"Mozilla/5.0 (iPhone; CPU iPhone OS 17_6_1 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Mobile/15E148 MicroMessenger/8.0.49(0x18003112) NetType/WIFI Language/zh_CN"
            #"Referer":"https://servicewechat.com/wx79a294b1faf462b1/427/page-frame.html"
        }
        data_sztc1 = {
            "method":"webapi.prepay.getPrepaymentInfo",
            "params":{"plateNumber":chepai,
            "plateColor":ys}
            #"token":"eyJ0eXAiOiJqd3QiLCJhbGciOiJSUzI1NiJ9.eyJqdGkiOiJaamN5T0Rka05tUXRNREl3WkMwMFltVTBMVGhoT1dZdFlqVTVOR1l5TnpVd1kyUmwiLCJleHAiOjE3MjQyMTk2ODh9.dXX_3XKyHEn0zW1f4nZ3OnBJFRJPuoj-Xc0QP5o5ldA3OaDk4M-knhoewkvyCD7d49FNHElaqJCoGgkbFbIJGkkrYoA41CnLniTIFNxIfP_GSppYjUZG_H7a3x9Y8QXYKWcgciSzelU5bnG_DSCbVExhe2XsuRPddzcur-0UhvA0vppA9SaYRocbp4VrX1i_oFgiWYlQqQAMSNSsv529Bem8hcL5-dCZ8G0f2CWoSRbGkIerB-AyWtJBHy_nVeyC-4_gylH0j2eMyYpFJXSBOKpeB8PXPxxfEMTtXAeYVoVcEEW8Vvu7-C9gKsSJlpDoOk_5vz9Tldwx3YdgGEdsJw"
        }
        try:
            r1 = requests.post(url=url_sztc1, headers=headers_sztc1, json=data_sztc1)
            #r1 = requests.get(url=url_sztc1, headers=headers_sztc1)
            r1.raise_for_status()
        except:
            print(f"\n请求异常：{chepai}  {ptmc} \n")
        else:
          r11 = r1.text
          #print(r11)
          dz = re.findall('(?<=parkinglotName\":\").*?(?=\")',r11)
          if dz == []:
              with open(rz100, "a", encoding="utf-8") as file:
                  file.write(f"{ptmc}-车牌：{chepai}=={chepai}{r11}\n\n")
          else:
            dz = dz[0]
            dz1 = re.findall('(?<=parkinglotAddress\":\").*?(?=\")',r11)
            if dz1 == []:
                print
            else:
                dz1 = dz1[0]
            sj = re.findall('(?<=entranceTime\":).*?(?=\,)',r11)
            if sj == []:
                sj = "时间未知"
            else:
                sj = sj[0]#获取时间戳
                sj = sj[0:10]#十位时间戳
                sj = int(sj)#转化数字
                sj = datetime.datetime.fromtimestamp(sj)
            tl = re.findall('(?<=parkingTime\":\").*?(?=\")',r11)
            if tl == []:
                print
            else:
                tl = tl[0]
            text = f"平台：{ptmc}\n车牌：{chepai}\n地址：{dz}\n地址：{dz1}\n入场：{sj}\n停留：{tl}\n\n"
            print(text)
            检测结果 = 发送检测(text, f"{ptmc}  {chepai}  {sj}")
            if 检测结果:
                print(检测结果)       
        
        
        sj10 = (int(time.mktime(time.localtime(time.time()))))#时间戳
        sj13=random.randrange(100,333)#随礼3位数
        sj13 = f"{sj10}{sj13}"  #13位时间戳组合
######    鸿绪安驰         ######
        ptmc = "1008"
        url_hxactc1 = f"https://pay.suzhoubao.cn/converge/mvcapi/v1/h5/netpay/queryFee"
        headers_hxactc1 = {
            "Host":"pay.suzhoubao.cn",
            "Accept":"*/*",
            "Sec-Fetch-Site":"same-origin",
            "Accept-Language":"zh-CN,zh-Hans;q=0.9",
            "Accept-Encoding":"gzip, deflate, br",
            "Sec-Fetch-Mode":"cors",
            "token":"",
            "Origin":"https://pay.suzhoubao.cn",
            
            "User-Agent":"Mozilla/5.0 (iPhone; CPU iPhone OS 17_6_1 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Mobile/15E148 MicroMessenger/8.0.49(0x18003112) NetType/4G Language/zh_CN",
            "Referer":"https://pay.suzhoubao.cn/h5/pages/road-payment/road-payment?ccbUserAgent=&urlType=2",
            "Connection":"keep-alive",
            "Content-Type":"application/json",
            "Sec-Fetch-Dest":"empty"
        }
        data_hxactc1 = {
            "plateNo":chepai,
            "ccbUserAgent":"",
            "urlType":"2",
            "empId":"",
            "deviceCode":"",
            "paySourceType":8,
            "platformCode":"6230883870"
            #"traceId":"grvgbcvoujubbktp"
        }
        try:
            r1 = requests.post(url=url_hxactc1, headers=headers_hxactc1, json=data_hxactc1)
            #r1 = requests.get(url=url_hxactc1, headers=headers_hxactc1)
            r1.raise_for_status()
        except:
            print(f"\n请求异常：{chepai}  {ptmc} \n")
        else:
          r11 = r1.text
          #print(r11)
          dz = re.findall('(?<=pname\":\").*?(?=\")',r11)
          if dz == []:
              with open(rz100, "a", encoding="utf-8") as file:
                  file.write(f"{ptmc}-车牌：{chepai}=={r11}\n\n")
          else:
            dz = dz[0]
            sj = re.findall('(?<=itime\":).*?(?=\,)',r11)
            if sj == []:
                sj = "时间未知"
            else:
                sj = sj[0]#获取时间戳  转换日期
                #sj = sj[0:10]#十位时间戳
                sj = int(sj)#转化数字
                sj1 = sj
                sj = datetime.datetime.fromtimestamp(sj)#转换日期
            tl = re.findall('(?<=timeMillis\":).*?(?=\,)',r11)
            if tl == []:
                print
            else:
                # 秒数  转换?天?小时?分钟?秒
                tl = tl[0]
                tl = int(tl)#字符串 转换数字 
                tl = tl - sj1
                # 秒数  转换?天?小时?分钟?秒
                m, s = divmod(tl, 60)#变量秒数,秒数
                h, m = divmod(m, 60)#转换分钟数
                d, h = divmod(h, 24)#转换天数+小时
                tl = f"{d}天{h}时{m}分{s}秒"
            zp = re.findall('(?<=url\":\").*?(?=\")',r11)
            if zp == []:
                print
            else:
                zp = zp[0]
            text = f"平台：{ptmc}\n车牌：{chepai}\n地址：{dz}\n入场：{sj}\n停留：{tl}\n照片：{zp}\n\n"
            print(text)
            检测结果 = 发送检测(text, f"{ptmc}  {chepai}  {sj}")
            if 检测结果:
                print(检测结果)
        
        
######    北京当前         ######
        ptmc = "北京当前"
        import json
        sj13 = int(time.time() * 1000)
        data = {
            "appId": "10013",
            "timestamp": sj13,
            "data": {
                "entryTime": "",
                "parkId": "",
                "vehplateNo": chepai
            }
        }
        json_str = json.dumps(data, ensure_ascii=False, separators=(',', ':'))
        key = 'VGqqoSYhRtloi67II3G67h0Ag5JJjF'
        digest = hmac.new(key=key.encode('utf-8'),msg=json_str.encode('utf-8'),digestmod=hashlib.md5).digest()
        base64_signature = base64.b64encode(digest).decode('utf-8')
        signature = quote(base64_signature, safe='')  # 编码所有特殊字符
        url_北京当前 = f"https://www.bjetc.cn/svipcard/parking/park/parkPayInfoQueryNew"
        headers_北京当前 = {
            "Host":"www.bjetc.cn",
            "Connection":"keep-alive",
            #"Content-Length":"147",
            "clientType":"applet",
            "content-type":"application/json",
            "refresh":"",
            "version":"4.2.3",
            "Accept-Encoding":"gzip,compress,br,deflate",
            "User-Agent":uatou[random.randrange(0,585)].strip(),
            "Referer":"https://servicewechat.com/wxdaf2abc3627e2543/220/page-frame.html"
        }
        payload = {
            "appId":"10013",
            "timestamp":sj13,
            "data":{
                "entryTime":"",
                "parkId":"",
                "vehplateNo":chepai
            },
            "signature":signature
        }
        try:
            data = requests.post(url=url_北京当前, headers=headers_北京当前, json=payload)
            data.raise_for_status()
        except:
            print(f"\n请求异常：北京当前")#{chepai}  {ptmc}\n")
        else:
            data = data.text
            #print(data)
            if "entryTime" in data:
                inTime = re.findall(r'"entryTime"\s*:\s*"([^"]+)"', data)
                parkName = re.findall(r'"parkName"\s*:\s*"([^"]+)"', data)
                stopTime = re.findall(r'"parkDuration"\s*:\s*"([^"]+)"', data)
                beizhu = re.findall(r'"parkId"\s*:\s*"([^"]+)"', data)
                
                inTime = inTime[0] if inTime else "未知时间"
                parkName = parkName[0] if parkName else "未知车场"
                stopTime = stopTime[0] if stopTime else "未知停留"
                beizhu = beizhu[0] if beizhu else "未知备注"
                data = re.findall(r'"\s*:\s*"([^"]+)"', data)
                
                text = f"平台：{ptmc}\n车牌：{chepai}\n地址：{parkName}\n入场：{inTime}\n停留：{stopTime}\n备注：{beizhu}\n整体：{data}\n\n"
                print(text)
                检测结果 = 发送检测(text, f"{ptmc}  {chepai}  {inTime}")
                if 检测结果:
                    print(检测结果)
            else:
                with open(rz100, "a", encoding="utf-8") as file:
                    file.write(f"{ptmc}-车牌：{chepai}=={data}\n\n")
        #sj13 = f"{sj10}{sj13}"  #13位时间戳组合
######    北京壹号智慧停车         ######
        ptmc = "北京壹号智慧停车"
        bianma =  f"oWNwE5K03g1cpBTTp-" + "".join(random.choices("ABCDEFGHJKLMNPQSabcdefghijklmnopqrstuvwxyz1234567890", k=10))
        url = f'https://parking.zparking-tech.com/gateway.do?t={sj13}'
        headers={
            'Host': 'parking.zparking-tech.com',
            'Accept': '*/*',
            'Sec-Fetch-Site': 'same-origin',
            'Accept-Language': 'zh-CN,zh-Hans;q=0.9',
            #'Accept-Encoding': 'gzip, deflate, br',
            'Sec-Fetch-Mode': 'cors',
            'Content-Type': 'application/json',
            'Origin': 'https://parking.zparking-tech.com',
            'User-Agent': uatou[random.randrange(0,585)].strip(),
                    #'Referer': f'https://parking.zparking-tech.com/h5/parking-pay-zhongguancun/pay/scan-pay?userKey=oWNwE5K03g1cpBTTp-2XHwkbJGz4&appletFlag=00&plate={urllib.parse.quote(vehicle)}',
                    #'Content-Length': '202',
            'Connection': 'keep-alive',
            'Sec-Fetch-Dest': 'empty',
        }
        json = {
            "method":"parking.openapi.v2.order.queryBill",
            "channel_id":"",
            "park_id":"",
            "plate":chepai,
            "appletFlag":"00",
            "userKey":bianma,
            "app_id":"2020032799776956",
            "sign_type":"NONE"
        }
        try:
            data = requests.post(url=url, headers=headers, json=json)
            #r1 = requests.get(url=url_hxactc1, headers=headers_hxactc1)
            data.raise_for_status()
        except:
            print(f"\n请求异常：{chepai}  {ptmc} \n")
        else:
            data = data.text
            #print(data)
            if "parkName" not in data:
                with open(rz100, "a", encoding="utf-8") as file:
                  file.write(f"{ptmc}-车牌：{chepai}=={data}\n\n")
            else:
                inTime = re.findall(r'"enterTime"\s*:\s*"([^"]+)"', data)
                parkName = re.findall(r'"parkName"\s*:\s*"([^"]+)"', data)
                stopTime = re.findall(r'"parkingTime"\s*:\s*"([^"]+)"', data)
                beizhu = re.findall(r'"enterImg"\s*:\s*"([^"]+)"', data)
                inTime = inTime[0] if inTime else "未知时间"
                parkName = parkName[0] if parkName else "未知车场"
                stopTime = stopTime[0] if stopTime else "未知停留"
                beizhu = beizhu[0] if beizhu else "未知备注"
                text = f"平台：{ptmc}\n车牌：{chepai}\n地址：{parkName}\n入场：{inTime}\n停留：{stopTime}\n备注：{beizhu}\n\n"
                print(text)
                检测结果 = 发送检测(text, f"{ptmc}  {chepai}  {inTime}")
                if 检测结果:
                    print(检测结果)
                    
        
        #sj13 = f"{sj10}{sj13}"  #13位时间戳组合
######    臻好停小程序         ######
        ptmc = "臻好停小程序"
        url = f'https://parkingczsmall.ymlot.cn/Pay/GetOrderCarNo?t=0.9427263749629763'
        headers={
            'Host': 'parkingczsmall.ymlot.cn',
            'Connection': 'keep-alive',
            'content-type': 'application/json',
            'Accept-Encoding': 'gzip,compress,br,deflate',
            'User-Agent': uatou[random.randrange(0,585)].strip(),
            'Referer': 'https://servicewechat.com/wx9ca7fdb95553a50f/54/page-frame.html',
        }
        json = {
            "parkno":"",
            "carno":chepai,
            "appid":"wx9ca7fdb95553a50f",
            "usersno":"U1743691879950217",
            "phone":""
        }
        try:
            data = requests.post(url=url, headers=headers, json=json)
            #r1 = requests.get(url=url_hxactc1, headers=headers_hxactc1)
            data.raise_for_status()
        except:
            print(f"\n请求异常：{chepai}  {ptmc} \n")
        else:
            data = data.text
            #print(data)
            if "ParkOrder_No" not in data:
                with open(rz100, "a", encoding="utf-8") as file:
                  file.write(f"{ptmc}-车牌：{chepai}=={data}\n\n")
            else:
                inTime = re.findall(r'"ParkOrder_EnterTime"\s*:\s*"([^"]+)"', data)
                parkName = re.findall(r'"ParkOrder_No"\s*:\s*"([^"]+)"', data)
                stopTime = re.findall(r'"ParkOrder_ParkNo"\s*:\s*"([^"]+)"', data)
                beizhu = re.findall(r'"ParkOrder_EnterImgPath"\s*:\s*"([^"]+)"', data)
                
                inTime = inTime[0] if inTime else "未知时间"
                parkName = parkName[0] if parkName else "未知车场"
                stopTime = stopTime[0] if stopTime else "未知停留"
                beizhu = beizhu[0] if beizhu else "未知备注"
                if parkName != "未知车场" and stopTime != "未知停留":
                    url = f'https://parkingczsmall.ymlot.cn/Pay/GetParkOrder?t=0.3199797596279498'
                    headers={
                        'Host': 'parkingczsmall.ymlot.cn',
                        'Connection': 'keep-alive',
                        'content-type': 'application/json',
                        'Accept-Encoding': 'gzip,compress,br,deflate',
                        'User-Agent': uatou[random.randrange(0,585)].strip(),
                        'Referer': 'https://servicewechat.com/wx9ca7fdb95553a50f/54/page-frame.html',
                    }
                    json = {
                        "parkno":stopTime,
                        "orderno":parkName,
                        "appid":"wx9ca7fdb95553a50f",
                        "usersno":"U1743691879950217",
                        "phone":""
                    }
                    try:
                        data = requests.post(url=url, headers=headers, json=json)
            #r1 = requests.get(url=url_hxactc1, headers=headers_hxactc1)
                        data.raise_for_status()
                    except:
                        print(f"\n请求异常：{chepai}  {ptmc} \n")
                    else:
                        data = data.text
                        if "Parking_Name" not in data:
                            with open(rz100, "a", encoding="utf-8") as file:
                              file.write(f"{ptmc}-车牌：{chepai}=={data}\n\n")
                        else:
                            parkName = re.findall(r'"Parking_Name"\s*:\s*"([^"]+)"', data)
                            stopTime = re.findall(r'"Parking_Add"\s*:\s*"([^"]+)"', data)
                            parkName = parkName[0] if parkName else "未知车场"
                            stopTime = stopTime[0] if stopTime else "未知地址"
                text = f"平台：{ptmc}\n车牌：{chepai}\n地址：{parkName}\n入场：{inTime}\n停留：{stopTime}\n备注：{beizhu}\n\n"
                print(text)
                检测结果 = 发送检测(text, f"{ptmc}  {chepai}  {inTime}")
                if 检测结果:
                    print(检测结果)
######       优约行      ######
        ptmc = "优约行"
        url = f'https://api.uyuexing.com/micro/orderService/orderEnter/getByCarNum'
        headers = {
            'Host': 'api.uyuexing.com',
            'Connection': 'keep-alive',
            'token': 优约行验证码,
            'content-type': 'application/x-www-form-urlencoded',
            'Accept-Encoding': 'gzip,compress,br,deflate',
            'User-Agent': uatou[random.randrange(0,585)].strip(),
            'Referer': 'https://servicewechat.com/wxce6fdd3f8a2e877d/255/page-frame.html',
        }
        data = {
            "isExit": "0",
            "carNum": chepai,  # 自动进行URL编码
            "parkCode": "",
            "deviceId": "",
            "uid": "1910393202208247810"
        }
        try:
            data = requests.post(url=url, headers=headers, data=data)
            data.raise_for_status()
        except:
            print(f"\n请求异常：优约行")#{chepai}  {ptmc}\n")
        else:
            data = data.text
            #print(f"优约行\n{vehicle}{data}")
            if "parkCode" not in data:
                with open(rz100, "a", encoding="utf-8") as file:
                    file.write(f"{ptmc}-车牌：{chepai}=={data}\n\n")
            else:
                inTime = re.findall(r'"enterTime"\s*:\s*"([^"]+)"', data)
                parkName = re.findall(r'"parkCode"\s*:\s*"([^"]+)"', data)
                stopTime = re.findall(r'"stopTime"\s*:\s*"([^"]+)"', data)
                beizhu = re.findall(r'"enterFullImage"\s*:\s*"([^"]+)"', data)
                if parkName != []:
                    url = f'https://api.uyuexing.com/micro/baseService/park/tempParkInfo?parkCode=D8CB8A357EB1R78NE&uid=1910393202208247810'
                    headers = {
                        'Host': 'api.uyuexing.com',
                        'Connection': 'keep-alive',
                        'token': 优约行验证码,
                        'content-type': 'application/x-www-form-urlencoded',
                        'Accept-Encoding': 'gzip,compress,br,deflate',
                        'User-Agent': uatou[random.randrange(0,585)].strip(),
                        'Referer': 'https://servicewechat.com/wxce6fdd3f8a2e877d/255/page-frame.html',
                    }
                    
                    try:
                        data = requests.get(url=url, headers=headers)
                        data.raise_for_status()
                    except:
                        print(f"\n请求异常：优约行")#{chepai}  {ptmc}\n")
                    else:
                        data = data.text
                        #print(f"优约行\n{vehicle}{data}")
                        parkName = re.findall(r'"name"\s*:\s*"([^"]+)"', data)
                
                inTime = inTime[0] if inTime else "未知时间"
                parkName = parkName[0] if parkName else "未知车场"
                stopTime = stopTime[0] if stopTime else "未知停留"
                beizhu = beizhu[0] if beizhu else "未知备注"
                data = re.findall(r'"\s*:\s*"([^"]+)"', data)
               
                text = f"平台：{ptmc}\n车牌：{chepai}\n地址：{parkName}\n入场：{inTime}\n停留：{stopTime}\n备注：{beizhu}\n\n全部记录：\n{data}\n"
                print(text)
                检测结果 = 发送检测(text, f"{ptmc}  {chepai}  {inTime}")
                if 检测结果:
                    print(检测结果)
        
        
    print(f"第10 北京1-12-{xhcs}遍运行结束,等待{xhjg}秒继续")
    time.sleep(xhjg)
  print(f"第10 北京1-12结束")

def xc11():
  xhcs = 0   #循环次数
  xhjg = xhjg1 * 60#设置分钟数
  for i in range(xhzs):  #循环次数设置
    xhcs = xhcs + 1
    for chepai in 列表车牌:
        chepai1 = urllib.parse.quote(chepai)
        #a=random.randrange(1,3)
        #time.sleep(a)#强制等待
        with open(TZrz0, "r", encoding="utf-8") as tzrz:
            tzrz = tzrz.readlines()[-1].strip()
            if tzrz == "停止":
                sys.exit()#停止运行
            while tzrz == "暂停":
                time.sleep(60)
                with open(TZrz0, "r", encoding="utf-8") as tzrz:
                    tzrz = tzrz.readlines()[-1].strip()
        sj = (int(time.mktime(time.localtime(time.time()))))
        sj13=random.randrange(100,333)
        sj = f"{sj}{sj13}"  #13位时间戳

#####         雄安乐泊           #####    
        ptmc = "1101"
        url_xiongan = f"https://car-wechat.xionganbc.com/applet/2.0/order/getCarDebtList?plateNumber={chepai}&plateColor=0&pageNum=1&pageSize=10"
        headers_xiongan = {
          "Content-Type":"application/x-www-form-urlencoded"
        } 
        try:
            r1 = requests.post(url=url_xiongan, headers=headers_xiongan)
            #print(r.text)
            r1.raise_for_status()
        except:
            print(f"\n请求异常：{chepai}  {ptmc} \n")
        else:
          r11 = r1.json()
          desc = r11["desc"]
          jg = "success"
          if jg == desc:
          #print("在停车",r11,"\n")
            r11 = r1.text
            dz = re.findall('(?<=parkName\":\").*?(?=\")',r11)
            sj = re.findall('(?<=entryTime\":\").*?(?=\")',r11)
            tl = re.findall('(?<=parkTime\":\").*?(?=\")',r11)
            bz = re.findall('(?<=entryChannelName\":\").*?(?=\")',r11)
            #print('dz=',dz,'\nsj=',sj,'\ntl=',tl)
            if dz == []:
                print
            else:
                dz = dz[0]
            if sj == []:
                sj ="时间未知"
            else:
                sj = sj[0]
            if tl == []:
                print
            else:
                tl = tl[0]
            bz = bz[0] if bz else "未知备注"
            text = f"平台：雄安乐泊\n车牌：{chepai}\n地址：{bz}\n地址：{dz}\n入场：{sj}\n停留：{tl}\n\n\n"
            print(text)
            检测结果 = 发送检测(text, f"{ptmc}  {chepai}  {sj}")
            if 检测结果:
                print(检测结果)
            
    
        sj = (int(time.mktime(time.localtime(time.time()))))
        sj13=random.randrange(100,333)
        sj = f"{sj}{sj13}"  #13位时间戳
        #print("时间戳====",sj)

#####         唐山通宝           #####    
        ptmc = "1102"
        url_tangshantongbao = f"https://p2.aliyunparking.com/parking-api/api/pay/getInCarPayInfo?carNumber={chepai1}&parkId=&payScene=0&timestamp={sj}"
        headers_tangshantongbao = {
          "Content-Type":"application/x-www-form-urlencoded",
          "User-Agent":"Mozilla/5.0 (iPhone; CPU iPhone OS 17_3 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Mobile/15E148 MicroMessenger/8.0.47(0x18002f28) NetType/WIFI Language/zh_CN"
        } 
        try:
            r1 = requests.post(url=url_tangshantongbao, headers=headers_tangshantongbao)
            r1.raise_for_status()
        except:
            print(f"\n请求异常：{chepai}  {ptmc} \n")
        else:
          r11 = r1.json()
          #print(r11)
          msg = r11["msg"]
          jg = "成功"
          if jg == msg:
            r11 = r1.json()["data"]
            dz = r11["parkName"]
            sj = r11["inTime"]
            tl = r11["parkTime"]
            zp = r11["inImg"]
            
            text = f"平台：{ptmc}\n车牌：{chepai}\n地址：{dz}\n入场：{sj}\n停留：{tl}\n照片：{zp}\n\n\n"
            print(text)
            检测结果 = 发送检测(text, f"{ptmc}  {chepai}  {sj}")
            if 检测结果:
                print(检测结果)
            
    
        sj = (int(time.mktime(time.localtime(time.time()))))
        sj13=random.randrange(100,333)
        sj = f"{sj}{sj13}"  #13位时间戳
        #print("时间戳====",sj)
        
######      张家口       ######
        ptmc = "1103"
        id = "9230a9e4484a884d493128add3a52c6f"
        url_zjktc1 = f"http://pda.zjk.aipark.com/uniapp/2.0//order/getCarDebtList"
        headers_zjktc1 = {
            "Host":"pda.zjk.aipark.com",
            "Accept":"*/*",
            "source":"wechat",
            "Accept-Language":"zh-CN,zh-Hans;q=0.9",
            "Accept-Encoding":"gzip, deflate",
            "Content-Type":"application/x-www-form-urlencoded",
            "Origin":"http://pda.zjk.aipark.com",
            #"Session-Id":"87360ca9c7e07db5ddd390bb678794c8",
            "Connection":"keep-alive",
            "Referer":"http://pda.zjk.aipark.com/pages/plate-pay/plate-pay",
            "User-Agent":"Mozilla/5.0 (iPhone; CPU iPhone OS 17_6_1 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Mobile/15E148 MicroMessenger/8.0.49(0x18003137) NetType/4G Language/zh_CN",
            
        }
        data_zjktc1 = f"plateNumber={chepai1}&plateColor=0&pageNum=1&pageSize=10"
        try:
            r1 = requests.post(url=url_zjktc1, headers=headers_zjktc1, data=data_zjktc1)
            #r1 = requests.get(url=url_zjktc1, headers=headers_zjktc1)
            r1.raise_for_status()
        except:
            print(f"\n请求异常：{chepai}  {ptmc} \n")
        else:
          r11 = r1.text
          #print(r11)
          dz = re.findall('(?<=parkAddress\":\").*?(?=\")',r11)
          sj = re.findall('(?<=entryTime\":\").*?(?=\")',r11)
          tl = re.findall('(?<=parkTime\":\").*?(?=\")',r11)
          if dz == []:
              with open(rz100, "a", encoding="utf-8") as file:
                  file.write(f"{ptmc}-车牌：{chepai}=={r11}\n\n")
          else:
            dz = dz[0]
            if sj == []:
                sj = "时间未知"
            else:
                sj = sj[0]
            if tl == []:
                tl = "时间未知"
            else:
                tl = tl[0]
            parkRecordId = re.findall('(?<=parkRecordId\":\").*?(?=\")',r11)
            if parkRecordId == []:
                zp = "照片未知"
            else:
              parkRecordId = parkRecordId[0]
              url_zjktc2 = f"http://pda.zjk.aipark.com/uniapp/2.0//parkrecord/getGEnterExitPhotos/{parkRecordId}"
              headers_zjktc2 = {
                "Host":"pda.zjk.aipark.com",
                "source":"wechat",
                "Accept-Encoding":"gzip, deflate",
                "Connection":"keep-alive",
                "Accept":"*/*",
                "User-Agent":"Mozilla/5.0 (iPhone; CPU iPhone OS 17_6_1 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Mobile/15E148 MicroMessenger/8.0.49(0x18003137) NetType/4G Language/zh_CN",
                "Session-Id":id,
                "Referer":f"http://pda.zjk.aipark.com/pages/tabbar/order/parkListDetail/parkListDetail?parkRecordId={parkRecordId}&=",
                "Accept-Language":"zh-CN,zh-Hans;q=0.9",
              }
              #r2 = requests.post(url=url_zjktc2, headers=headers_zjktc2, json=data_zjktc2)
              try:
                  r2 = requests.get(url=url_zjktc2, headers=headers_zjktc2)
                  r2.raise_for_status()
              except:
                  print(f"\n请求异常：{chepai}  {ptmc}\n")
              else:
                r22 = r2.text
                zp = re.findall('(?<=enterFeatureUrl\":\").*?(?=\")',r22)
                if zp == []:
                    print
                else:
                    zp = zp[0]
            text = f"平台：{ptmc}\n车牌：{chepai}\n地址：{dz}\n入场：{sj}\n停留：{tl}\n照片：{zp}\n\n"
            print(text)
            检测结果 = 发送检测(text, f"{ptmc}  {chepai}  {sj}")
            if 检测结果:
                print(检测结果)
            
    
        sj = (int(time.mktime(time.localtime(time.time()))))
        sj13=random.randrange(100,333)
        sj = f"{sj}{sj13}"  #13位时间戳
        #print("时间戳====",sj)
        
#####         石家庄           #####       
        ptmc = "1104-1"
        vehicle = chepai
        plate_color = 2 if len(vehicle) == 8 else 0
        url = f'https://pay.ythtc.com/gateway/api/iotParkOrder/queryCarPayInfo?plateNo={urllib.parse.quote(vehicle)}&plateColor={plate_color}'
        headers={
            'Host': 'pay.ythtc.com',
            'Connection': 'keep-alive',
            'content-type': 'application/json',
            'Accept-Encoding': 'gzip,compress,br,deflate',
            'User-Agent': uatou[random.randrange(0,585)].strip(),
        }
        try:
            data = requests.get(url=url, headers=headers)
            data.raise_for_status()
        except:
            print(f"\n请求异常：石家庄当前")#{chepai}  {ptmc}\n")
        else:
            data = data.text
            if "innerCarCode" not in data:
                with open(rz100, "a", encoding="utf-8") as file:
                    file.write(f"{ptmc}-车牌：{chepai}=={data}\n\n")
            else:
                inner = re.findall(r'"innerCarCode"\s*:\s*"([^"]+)"', data)
                proje = re.findall(r'"projectCode"\s*:\s*"([^"]+)"', data)
                proje = proje[0] if proje else ""
                inner = inner[0] if inner else ""
                beizhu = re.findall(r'"needMoney"\s*:\s*([^}]+)', data)
                if inner != "" and proje != "":
                    url = f'https://pay.ythtc.com/gateway/api/iotParkOrder/queryCarPayInfoDetail?innerCarCode={inner}&projectCode={proje}&projectType={plate_color}'
                    
                    headers={
                        'Host': 'pay.ythtc.com',
                        'Connection': 'keep-alive',
                        'content-type': 'application/json',
                        'Accept-Encoding': 'gzip,compress,br,deflate',
                        'User-Agent': uatou[random.randrange(0,585)].strip(),
                    }
                    try:
                        data = requests.get(url=url, headers=headers)
                        data.raise_for_status()
                    except:
                        print(f"\n请求异常：石家庄当前")#{chepai}  {ptmc}\n")
                    else:
                        data = data.text
                inTime = re.findall(r'"inTime"\s*:\s*([^,]+)', data)
                parkName = re.findall(r'"projectName"\s*:\s*"([^"]+)"', data)
                stopTime = re.findall(r'"parkingTime"\s*:\s*([^,]+)', data)
                
    
                inTime = inTime[0] if inTime else "未知时间"
                parkName = parkName[0] if parkName else "未知车场"
                stopTime = stopTime[0] if stopTime else 0
                beizhu = beizhu[0] if beizhu else 0
                text = f"平台：{ptmc}-1\n车牌：{chepai}\n地址：石家庄市{parkName}\n入场：{datetime.datetime.fromtimestamp(int(inTime))}\n停留：{时分(int(stopTime))}\n备注：{int(beizhu)/100}元\n\n"
                print(text)
                检测结果 = 发送检测(text, f"{ptmc}  {chepai}  {datetime.datetime.fromtimestamp(int(inTime))}")
                if 检测结果:
                    print(检测结果)
        
        ptmc = "114-2"
        url = f'https://pay.ythtc.com/gateway/api/iotParkOrder/list'
        headers={
            'Host': 'pay.ythtc.com',
            'Connection': 'keep-alive',
            'content-type': 'application/json',
            'Accept-Encoding': 'gzip,compress,br,deflate',
            'User-Agent': uatou[random.randrange(0,585)].strip(),
        }
        json = {
            "plateColor":plate_color,
            "plateNo":vehicle,
            "orderType":"0",
            "current":1,
            "size":"20"
        }
        try:
            data = requests.post(url=url, headers=headers, json=json)
            data.raise_for_status()
        except:
            print(f"\n请求异常：石家庄历史")#{chepai}  {ptmc}\n")
        else:
            data = data.text
        url = f'https://pay.ythtc.com/gateway/api/iotParkOrder/noPay/listPage'
        json = {
            "plateNo":vehicle,
            "plateColor":plate_color,
            "month":""
        }
        try:
            data2 = requests.post(url=url, headers=headers, json=json)
            data2.raise_for_status()
        except:
            print(f"\n请求异常：石家庄历史")#{chepai}  {ptmc}\n")
        else:
            data2 = data2.text
        if "projectName" not in data and "orderNo" not in data2:
            with open(rz100, "a", encoding="utf-8") as file:
                file.write(f"{ptmc}-车牌：{chepai}=={data}{data2}\n\n")
        else:
            inTime = re.findall(r'"inTime"\s*:\s*([^,]+)', data)
            parkName = re.findall(r'"projectName"\s*:\s*"([^"]+)"', data)
            stopTime = re.findall(r'"outTime"\s*:\s*([^,]+)', data)
            beizhu = re.findall(r'"berthNumber"\s*:\s*"([^"]+)"', data)
            beizhu2 = re.findall(r'"inPlateNoUrl"\s*:\s*"([^"]+)"', data)
            beizhu3 = re.findall(r'"inImgUrl"\s*:\s*"([^"]+)"', data)
            zhengti = ""
            if "projectName" in data:
                zuixiao = sorted([len(beizhu3), len(beizhu2), len(beizhu), len(stopTime), len(parkName), len(inTime)])
                for i in range(zuixiao[0]):
                    入场 = inTime[i] if inTime else 0
                    场所 = parkName[i] if parkName else "未知车场"
                    停留 = stopTime[i] if stopTime else 0
                    备注 = beizhu[i] if beizhu else "未知备注"
                    备注2 = beizhu2[i] if beizhu2 else "未知照片"
                    备注3 = beizhu3[i] if beizhu3 else "未知照片"
                    zhengti = f'{zhengti}\n场所: 石家庄市{场所}\n入场: {datetime.datetime.fromtimestamp(int(入场))}\n停留: {datetime.datetime.fromtimestamp(int(停留))}\n备注: {备注}\n照片:{备注2}\n照片:{备注3}\n'
              
            orderN = re.findall(r'"orderNo"\s*:\s*"([^"]+)"', data2)
            if "orderNo" in data2:
                for i in range(len(orderN)):
                    orderNo = orderN[i] if orderN else "未知"
                    if orderNo != "未知":
            
                        url = f'https://pay.ythtc.com/gateway/api/iotParkOrder/queryOweFeeDetail?oweOrderNo={orderNo}'
                        headers={
                            'Host': 'pay.ythtc.com',
                            'Connection': 'keep-alive',
                            'content-type': 'application/json',
                            'Accept-Encoding': 'gzip,compress,br,deflate',
                            'User-Agent': uatou[random.randrange(0,585)].strip(),
                        }
                        try:
                            data3 = requests.get(url=url, headers=headers)
                            data3.raise_for_status()
                        except:
                            print(f"\n请求异常：石家庄历史")#{chepai}  {ptmc}\n")
                        else:
                            data3 = data3.text
                            if "inTime" in data3:
                                inTime = re.findall(r'"inTime"\s*:\s*([^,]+)', data3)
                                parkName = re.findall(r'"projectName"\s*:\s*"([^"]+)"', data3)
                                stopTime = re.findall(r'"outTime"\s*:\s*([^,]+)', data3)
                                beizhu = re.findall(r'"berthNumber"\s*:\s*"([^"]+)"', data3)
                                beizhu2 = re.findall(r'"inPlateNoUrl"\s*:\s*"([^"]+)"', data3)
                                beizhu3 = re.findall(r'"inImgUrl"\s*:\s*"([^"]+)"', data3)
                                beizhu4 = re.findall(r'"outImgUrl"\s*:\s*"([^"]+)"', data3)
                                入场 = inTime[0] if inTime else 0
                                场所 = parkName[0] if parkName else "未知车场"
                                停留 = stopTime[0] if stopTime else 0
                                备注 = beizhu[0] if beizhu else "未知备注"
                                备注2 = beizhu2[0] if beizhu2 else "未知照片"
                                备注3 = beizhu3[0] if beizhu3 else "未知照片"
                                备注4 = beizhu4[0] if beizhu4 else "未知照片"
                                data3 = re.findall(r'"\s*:\s*([^,]+)', data3)
                                zhengti = f'{zhengti}\n场所: 石家庄市{场所}\n入场: {datetime.datetime.fromtimestamp(int(入场))}\n停留: {datetime.datetime.fromtimestamp(int(停留))}\n备注: {备注}\n照片:{备注2}\n照片:{备注3}\n照片:{备注4}\n{data3}/n'                    
            inTime = inTime[0] if inTime else 0
            parkName = parkName[0] if parkName else "未知车场"
            stopTime = stopTime[0] if stopTime else 0
            beizhu = beizhu[0] if beizhu else "未知备注"
            text = f"平台：{ptmc}-历史\n车牌：{chepai}\n地址：石家庄市{parkName}\n入场：{datetime.datetime.fromtimestamp(int(inTime))}\n停留：{datetime.datetime.fromtimestamp(int(stopTime))}\n备注：{beizhu}\n整体：{zhengti}\n\n\n"
            print(text)
            检测结果 = 发送检测(text, f"{ptmc}  {chepai}  {datetime.datetime.fromtimestamp(int(inTime))}")
            if 检测结果:
                print(检测结果)
            
        
######       任丘停车      ######
        ptmc = "1105"
        vehicle = chepai
        url = f'http://weixin.hjzhparking.com/umps/unipay'
        headers = {
            'Host': 'weixin.hjzhparking.com',
            'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8',
            'Upgrade-Insecure-Requests': '1',
            'Cookie': f'dx666888_openid=ocbZ_xI5ahshtaJYBH1NXc70yV0Q; randkey=202508210101cvz3lw0u84xicho4; history_cars=%5B%22%E4%BA%ACA88888%22%5D; dxparktoken=flGJMgx3z1aTGez3zJMvCepB2XNoIBIQ',
            'User-Agent': uatou[random.randrange(0,585)].strip(),
            'Accept-Language': 'zh-CN,zh-Hans;q=0.9',
            'Accept-Encoding': 'gzip, deflate',
            'Connection': 'keep-alive',
        }
        
        try:
            data = requests.get(url=url, headers=headers)
            data.raise_for_status()
        except:
            print(f"\n请求异常：任丘停车")#{chepai}  {ptmc}\n")
        else:
            data = data.headers.get('Set-Cookie')
            #print(f"任丘停车\n{vehicle}{data}")
            if "dxparktoken" not in data:
                with open(rz100, "a", encoding="utf-8") as file:
                    file.write(f"{ptmc}-车牌：{chepai}=={data}\n\n")
            else:
                dxparktoken = re.findall(r'dxparktoken=([^;]+)', data)
                url = f'http://weixin.hjzhparking.com/umps/api/query/parking'
                headers = {
                    'Host': 'weixin.hjzhparking.com',
                    'Accept': '*/*',
                    #'randkey': '202560s9xx685k2jxxd834tudp',
                    'X-Requested-With': 'XMLHttpRequest',
                    'dxparktoken': dxparktoken[0],
                    'Accept-Language': 'zh-CN,zh-Hans;q=0.9',
                    'Accept-Encoding': 'gzip, deflate',
                    'Content-Type': 'application/json;charset=UTF-8',
                    'Origin': 'http://weixin.hjzhparking.com',
                    'User-Agent': uatou[random.randrange(0,585)].strip(),
                    'Referer': 'http://weixin.hjzhparking.com/umps/unipay',
                    #'Content-Length': '149',
                    'Connection': 'keep-alive',
                    #'emp': '',
                    #'Cookie': 'dx666888_openid=ocbZ_xEiSuVrDSZkTCYtL3bEDoMg; randkey=202560s9xx685k2jxxd834tudp; history_cars=%5B%22%E4%BA%ACA99999%22%2C%22%E4%BA%ACA88888%22%5D; dxparktoken=OX3Goo9xrb8joAZsUpMLbfgjgiOfimBA',
                }
                json = {
                    "car_id":vehicle,
                    "carcolor":0,
                    "park_code":"",
                    "gate_code":"",
                    "appid":"dx666888",
                    #"openid":"ocbZ_xEiSuVrDSZkTCYtL3bEDoMg",
                    "client_type":"WX.JSAPI"
                }
                try:
                    data = requests.post(url=url, headers=headers, json=json)
                    data.raise_for_status()
                except:
                    print(f"\n请求异常：任丘")#{chepai}  {ptmc}\n")
                else:
                    data = data.text
                    #print(f"任丘当前停车\n{vehicle}{data}")
                    if "暂无停车记录" in data:
                         with open(rz100, "a", encoding="utf-8") as file:
                            file.write(f"{ptmc}-车牌：{chepai}=={data}\n\n")
                    else:
                        inTime = re.findall(r'"inTime"\s*:\s*"([^"]+)"', data)
                        parkName = re.findall(r'"parkname"\s*:\s*"([^"]+)"', data)
                        stopTime = re.findall(r'"outTime"\s*:\s*"([^"]+)"', data)
                        beizhu = re.findall(r'"inpic"\s*:\s*"([^"]+)"', data)
                        
                        regionname = re.findall(r'"regionname"\s*:\s*"([^"]+)"', data)
                        usertypename = re.findall(r'"usertypename"\s*:\s*"([^"]+)"', data)
                        parkTime = re.findall(r'"parkTime"\s*:\s*"([^"]+)"', data)
                        id = re.findall(r'"seatno"\s*:\s*"([^"]+)"', data)
                        
                        zhengti = ""
                        zuixiao = sorted([len(beizhu), len(id), len(parkTime), len(usertypename), len(regionname), len(beizhu), len(stopTime), len(parkName), len(inTime)])
                        if zuixiao[0] >= 2:
                            for i in range(zuixiao[0]):
                                zhengti = f'{zhengti}\n场所: {parkName[i]}-{regionname[i]}\n入场: {inTime[i]}\n离开: {stopTime[i]}\n停留：{parkTime[i]}\n性质：{usertypename[i]}--编号：{id[i]}\n备注: {beizhu[i]}\n'
                        inTime = inTime[-1] if inTime else "未知时间"
                        parkName = parkName[-1] if parkName else "未知车场"
                        stopTime = stopTime[-1] if stopTime else "未知停留"
                        beizhu = beizhu[-1] if beizhu else "未知备注"
                        
                        id = id[-1] if id else "未知编号"
                        parkTime = parkTime[-1] if parkTime else "未知停留"
                        usertypename = usertypename[-1] if usertypename else "未知性质"
                        regionname = regionname[-1] if regionname else "未知地址"
                        
                        text = f"平台：{ptmc}--当前在场\n车牌：{chepai}\n地址：任丘市{parkName}-{regionname}\n入场：{inTime}\n离开：{stopTime}\n停留：{parkTime}\n性质：{usertypename}--编号：{id}\n备注：{beizhu}\n\n全部记录：{zhengti}\n"
                        print(text)
                        #sys.exit()
                        检测结果 = 发送检测(text, f"{ptmc}  {chepai}  {inTime}")
                        if 检测结果:
                            print(检测结果)
                
                url = f'http://weixin.hjzhparking.com/umps/api/escape/query/parking'
                headers = {
                    'Host': 'weixin.hjzhparking.com',
                    'Accept': '*/*',
                    #'randkey': '202560s9xx685k2jxxd834tudp',
                    'X-Requested-With': 'XMLHttpRequest',
                    'dxparktoken': dxparktoken[0],
                    'Accept-Language': 'zh-CN,zh-Hans;q=0.9',
                    'Accept-Encoding': 'gzip, deflate',
                    'Content-Type': 'application/json;charset=UTF-8',
                    'Origin': 'http://weixin.hjzhparking.com',
                    'User-Agent': uatou[random.randrange(0,585)].strip(),
                    'Referer': 'http://weixin.hjzhparking.com/umps/unipay?plate=escape',
                    #'Content-Length': '134',
                    'Connection': 'keep-alive',
                    #'emp': '',
                    #'Cookie': 'dx666888_openid=ocbZ_xEiSuVrDSZkTCYtL3bEDoMg; randkey=202560s9xx685k2jxxd834tudp; history_cars=%5B%22%E4%BA%ACA99999%22%2C%22%E4%BA%ACA88888%22%5D; dxparktoken=9jVZVfldAgTG2DhhcBxIkYC8CvpxDTt9',
                }
                json = {
                    "car_id":vehicle,
                    "carcolor":0,
                    "park_code":"",
                    "appid":"dx666888",
                    #"openid":"ocbZ_xEiSuVrDSZkTCYtL3bEDoMg",
                    "client_type":"WX.JSAPI"
                }
                try:
                    data = requests.post(url=url, headers=headers, json=json)
                    data.raise_for_status()
                except:
                    print(f"\n请求异常：任丘")#{chepai}  {ptmc}\n")
                else:
                    data = data.text
                    #print(f"任丘欠费记录\n{vehicle}{data}")
                    if "parkname" not in data:
                         with open(rz100, "a", encoding="utf-8") as file:
                            file.write(f"{ptmc}-车牌：{chepai}=={data}\n\n")
                    else:
                        inTime = re.findall(r'"inTime"\s*:\s*"([^"]+)"', data)
                        parkName = re.findall(r'"parkname"\s*:\s*"([^"]+)"', data)
                        stopTime = re.findall(r'"outTime"\s*:\s*"([^"]+)"', data)
                        beizhu = re.findall(r'"inpic"\s*:\s*"([^"]+)"', data)
                        
                        regionname = re.findall(r'"regionname"\s*:\s*"([^"]+)"', data)
                        usertypename = re.findall(r'"usertypename"\s*:\s*"([^"]+)"', data)
                        parkTime = re.findall(r'"parkTime"\s*:\s*"([^"]+)"', data)
                        id = re.findall(r'"seatno"\s*:\s*"([^"]+)"', data)
                        zhengti1=""
                        zhengti = []
                        zuixiao = sorted([len(beizhu), len(id), len(parkTime), len(usertypename), len(regionname), len(beizhu), len(stopTime), len(parkName), len(inTime)])
                        if zuixiao[0] >= 2:
                            for i in range(zuixiao[0]):
                                text = f'入场: {inTime[i]}\n离开: {stopTime[i]}\n停留：{parkTime[i]}\n性质：{usertypename[i]}--编号：{id[i]}\n场所: 任丘市{parkName[i]}-{regionname[i]}\n备注: {beizhu[i]}\n'
                                zhengti.append(text)
                            inTime = sorted(inTime)
                            inTime = inTime[-1] if inTime else "未知时间"
                        
                        else:
                            inTime = inTime[-1] if inTime else "未知时间"
                            parkName = parkName[-1] if parkName else "未知车场"
                            stopTime = stopTime[-1] if stopTime else "未知停留"
                            beizhu = beizhu[-1] if beizhu else "未知备注"
                        
                            id = id[-1] if id else "未知编号"
                            parkTime = parkTime[-1] if parkTime else "未知停留"
                            usertypename = usertypename[-1] if usertypename else "未知性质"
                            regionname = regionname[-1] if regionname else "未知地址"
                            text = f'入场: {inTime}\n离开: {stopTime}\n停留：{parkTime}\n性质：{usertypename}--编号：{id}\n场所: 任丘市{parkName}-{regionname}\n备注: {beizhu}\n'
                            zhengti.append(text)
                        zhengti = sorted(zhengti)
                        for i in range(len(zhengti)):
                            zhengti1 = f'{zhengti1}\n{zhengti[i]}'
                        
                        text = f"平台：{ptmc}历史欠费记录\n车牌：{chepai}\n{zhengti[-1]}\n\n全部记录：{zhengti1}\n"
                        print(text)
                        检测结果 = 发送检测(text, f"{ptmc}  {chepai}  {inTime}")
                        if 检测结果:
                            print(检测结果)
                
        sj = (int(time.mktime(time.localtime(time.time()))))
        sj13=random.randrange(100,333)
        sj = f"{sj}{sj13}"  #13位时间戳
        #print("时间戳====",sj)
#############徐水停车##############
        ptmc = "1106"
        url_xushui = f"https://mpark.wisdomep.com/api/v3/mobile/bills?type=plateNo&plateNo={chepai1}&plateNoColor=&operatorId=&pageNum=1&pageSize=1000"
        headers = {
          'Host': 'mpark.wisdomep.com',
          'Connection': 'keep-alive',
          'version': '4.5.1.8',
          'appid': 'xs',
          'content-type': 'application/json',
          'project': 'xs',
          'Cookie': 'SESSION=MTQwMTJkYTUtOWRmMi00MmIwLTkxYTAtNDdjZTEyMjMxMDM0; Path=/; HttpOnly; SameSite=Lax',
          'platform': 'wx_mini',
          'Accept-Encoding': 'gzip,compress,br,deflate',
          'User-Agent': 'Mozilla/5.0 (iPhone; CPU iPhone OS 17_3 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Mobile/15E148 MicroMessenger/8.0.47(0x18002f2c) NetType/WIFI Language/zh_CN',
          'Referer': 'https://servicewechat.com/wx31c9fab7f1c7c499/74/page-frame.html'
        }
        try:
            r1 = requests.get(url=url_xushui, headers=headers)
            r1.raise_for_status()
        except:
            print(f"\n请求异常：{chepai}  {ptmc} \n")
        else:
          r11 = r1.text
          id = (re.findall(r"(?<=id\":).*?(?=\,)", r11))
          if id == []:
              with open(rz100, "a", encoding="utf-8") as file:
                  file.write(f"徐水停车-车牌：{chepai}=={r11}\n\n")
          else:
            id = id[0]
            url_xushui2 = f"https://mpark.wisdomep.com/api/v3/mobile/bills/{id}"
            try:
                r2 = requests.get(url=url_xushui2, headers=headers)
                r2.raise_for_status()
            except:
                print(f"\n请求异常：{chepai}  {ptmc}\n")
            else:
              r22 = r2.text
              jd = (re.findall(r"(?<=longitude\":\").*?(?=\")", r22))
              wd = (re.findall(r"(?<=latitude\":\").*?(?=\")", r22))
              jd = jd[0]
              wd = wd[0]
              sj = (re.findall(r"(?<=parkStartTime\":\").*?(?=\")", r22))
              if sj == []:
                  sj ="时间未知"
              else:
                  sj = sj[0]
              text = f"平台：{ptmc}\n车牌：{chepai}\n入场：{sj}\n高德地图经纬度：{jd},{wd}\n\n\n\n\n"
              print(text)
              检测结果 = 发送检测(text, f"{ptmc}  {chepai}  {sj}")
              if 检测结果:
                  print(检测结果)
              
    
        sj0 = (int(time.mktime(time.localtime(time.time()))))
        #sj13=random.randrange(100,333)
        #sj0 = f"{sj0}{sj13}"  #13位时间戳
######    唐山车泊易         ######
        ptmc = "117"
        url_tscbytc1 = f"https://www.cheboyi.com/user-api/api/user/order/listAll"
        headers_tscbytc1 = {
            "Host":"www.cheboyi.com",
            "Accept":"*/*",
            "Sec-Fetch-Site":"same-origin",
            "Accept-Language":"zh-CN,zh-Hans;q=0.9",
            "Accept-Encoding":"gzip, deflate, br",
            "Sec-Fetch-Mode":"cors",
            "Content-Type":"application/x-www-form-urlencoded",
            "Origin":"https://www.cheboyi.com",
            "User-Agent":"Mozilla/5.0 (iPhone; CPU iPhone OS 17_3 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Mobile/15E148 MicroMessenger/8.0.49(0x18003137) NetType/WIFI Language/zh_CN",
            #"Referer":"https://www.cheboyi.com/app-user/parkingPayment?source=0&identity=CBYTSZHTC&authCode=091CFJkl2wV5Pd4wvcml2L2K8X0CFJkn",
            
            "Connection":"keep-alive",
            "Sec-Fetch-Dest":"empty"
        }
        data_tscbytc1 = f"pageNum=1&pageSize=500&mainStatus=200&vehicleNum={chepai1}&isLogin=false&identity=CBYTSZHTC&terminalType=1"
        try:
            r1 = requests.post(url=url_tscbytc1, headers=headers_tscbytc1, data=data_tscbytc1)
            #r1 = requests.get(url=url_tscbytc1, headers=headers_tscbytc1)
            r1.raise_for_status()
        except:
            print(f"\n请求异常：{chepai}  {ptmc} \n")
        else:
          r11 = r1.text
          #print(r11)
          dz = re.findall('(?<=address\":\").*?(?=\")',r11)
          if dz == []:
              with open(rz100, "a", encoding="utf-8") as file:
                  file.write(f"{ptmc}-车牌：{chepai}=={r11}\n\n")
          else:
            dz = dz[0]
            sj = re.findall('(?<=comeTime\":\").*?(?=\")',r11)
            if sj == []:
                sj = "时间未知"
            else:
                sj = sj[0]
            dz1 = re.findall('(?<=name\":\").*?(?=\")',r11)
            if dz1 == []:
                print
            else:
                dz1 = dz1[0]
            tl = re.findall('(?<=totalTimeStr\":\").*?(?=\")',r11)
            if tl == []:
                print
            else:
                tl = tl[0]
            text = f"平台：{ptmc}\n车牌：{chepai}\n地址：{dz}\n地址：{dz1}\n入场：{sj}\n停留：{tl}\n"
            
            print(text)
            
            检测结果 = 发送检测(text, f"{ptmc}  {chepai}  {sj}")
            if 检测结果:
                print(检测结果)
            
    
        sj10 = (int(time.mktime(time.localtime(time.time()))))#时间戳
        sj13=random.randrange(100,333)#随礼3位数
        sj13 = f"{sj10}{sj13}"  #13位时间戳组合
######       保定泊车      ######
        ptmc = "1108"
        url_bdbt1 = f"https://baoding.cscecparking.com/mvcapi/v1/h5/netpay/queryFee"
        headers_bdbt1 = {
            "Host":"baoding.cscecparking.com",
            "Connection":"keep-alive",
            
            #"token":"eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJ0b2tlbiI6InpFQWhzc1RLQ2gxakdhUEkifQ._kGwfeqktetnrK4QJikTyxECfhs8vcp1X_-tPbVuPEY",
            "content-type":"application/json",
            "Accept-Encoding":"gzip,compress,br,deflate",
            "User-Agent":"Mozilla/5.0 (iPhone; CPU iPhone OS 18_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Mobile/15E148 MicroMessenger/8.0.49(0x18003112) NetType/WIFI Language/zh_CN",
            #"Referer":"https://servicewechat.com/wx466b37be48120cbc/8/page-frame.html"
        }
        data_bdbt1 = {
            "plateNo":chepai,
            "empId":"",
            "deviceCode":"",
            "paySourceType":8,
            #"appId":"wx466b37be48120cbc",
            "platformCode":"276048899",
            "traceId":""
        }
        try:
            r1 = requests.post(url=url_bdbt1, headers=headers_bdbt1, json=data_bdbt1)
            #r1 = requests.get(url=url_bdbt1, headers=headers_bdbt1)
            r1.raise_for_status()
        except:
            print(f"\n请求异常：{chepai}  {ptmc} \n")
        else:
          r11 = r1.text
          dz = re.findall('(?<=pname\":\").*?(?=\")',r11)
          if dz == []:
              with open(rz100, "a", encoding="utf-8") as file:
                  file.write(f"{ptmc}-车牌：{chepai}=={r11}\n\n")
          else:
            dz = dz[0]
            sj = re.findall('(?<=itime\":).*?(?=\,)',r11)
            if sj == []:
                sj = "时间未知"
            else:
                sj = sj[0]
                sj = int(sj)#转化数字
                sj = datetime.datetime.fromtimestamp(sj)#转换日期
            tl = re.findall('(?<=url\":\").*?(?=\")',r11)
            je = re.findall('(?<=nmon\":).*?(?=\,)',r11)
            if tl == []:
                tl = "时间未知"
            else:
                tl = tl[0]
            if je == []:
                je = "未知金额"
            else:
                je = je[0]
                je = int(je)
                je = je / 100
            text = f"平台：{ptmc}\n车牌：{chepai}\n地址：保定市{dz}\n入场：{sj}\n金额：{je}\n照片：{tl}\n\n"
            
            print(text)
            
            检测结果 = 发送检测(text, f"{ptmc}  {chepai}  {sj}")
            if 检测结果:
                print(检测结果)
            
    
        sj10 = (int(time.mktime(time.localtime(time.time()))))#时间戳
        sj13=random.randrange(100,333)#随礼3位数
        sj13 = f"{sj10}{sj13}"  #13位时间戳组合
######      廊坊       ######
        ptmc = "1109"
        url_lftc1 = f"https://city-langfang.keytop.cn/city-consumer/consumer/plateForm/carUnpaidOrder"
        headers_lftc1 = {
            "Host":"city-langfang.keytop.cn",
            "Connection":"keep-alive",
            "Content-Type":"application/json;charset=UTF-8",
            "Accept":"application/json, text/plain, */*",
            "Sec-Fetch-Site":"same-origin",
            "Accept-Language":"zh-CN,zh-Hans;q=0.9",
            "sourceChannel":"1",
            #"token":"83_oGRhYX1eJ4byv05DmCWDqEOiRq7gyTkNmh4Siq_di8tf_QPbHY0_6WhgqHKs__urxZEl966m3pZpTXaLidQmeVbVFlV9B6kVvYmYkwaUM8U",
            "Sec-Fetch-Mode":"cors",
            "Origin":"https://city-langfang.keytop.cn",
            "applicationId":"2",
            "User-Agent":"Mozilla/5.0 (iPhone; CPU iPhone OS 17_6_1 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Mobile/15E148 MicroMessenger/8.0.49(0x18003112) NetType/WIFI Language/zh_CN",
            #"Referer":"https://city-langfang.keytop.cn/OrderListbySearch?code=011naIkl2aDQ3e4WJwll2Ysfnt2naIke&state=hsn54v8ya8reccq11j1h&carNo=%E4%BA%ACA99999",
            
            "Accept-Encoding":"gzip, deflate, br",
            "Sec-Fetch-Dest":"empty",
            #"Cookie":"Login-Status=2; tfstk=fQQStOZwdWNPCl6sC3F2cJ7xCCYuQ9aNeXOds63r9ULJdW6A1w-dU74p9tCpva5ey6CdC6JyYp88i96OFHJRKUkQRtTJxgJeUpTCtOO7gPzNZ_YHWRya7HUOL08Hpy8KpONKqeeaQrzNZ_YHJM5cjWGPMKABppLdpEpvnBRJJLKKHmd6HpLpJ9Cv1duXgPvGNSQONY8b2d1Jh2GflLKSq_pjJ2Qj739s8KgKJZORixNerVyDcM1NznOYRXOffsBHe_UIOIs1MttNuxSy1AJ1fSiIGh0pG0VbGDmeiQgWXQAtUfxJiIyaGSiFO3dDGdPbGDmH2IAmsSNjY61.."
        }
        data_lftc1 = {
            "carNo":chepai,
            "bindFlag":"false",
            "queryTypeFlag":"true"
        }
        try:
            r1 = requests.post(url=url_lftc1, headers=headers_lftc1, json=data_lftc1)
            #r1 = requests.get(url=url_lftc1, headers=headers_lftc1)
            r1.raise_for_status()
        except:
            print(f"\n请求异常：{chepai}  {ptmc} \n")
        else:
          r11 = r1.text
          dz = re.findall('(?<=parkName\":\").*?(?=\")',r11)
          if dz == []:
              with open(rz100, "a", encoding="utf-8") as file:
                  file.write(f"{ptmc}-车牌：{chepai}=={r11}\n\n")
          else:
            dz = dz[0]
            sj = re.findall('(?<=inTime\":\").*?(?=\")',r11)
            if sj == []:
                sj = "时间未知"
            else:
                sj = sj[0]
            tl = re.findall('(?<=parkCode\":\").*?(?=\")',r11)
            je = re.findall('(?<=id\":\").*?(?=\")',r11)
            if tl == []:
                tl = "时间未知"
            else:
                tl = tl[0]
            if je == []:
                je = "未知金额"
            else:
                je = je[0]
                url_lftc2 = f"https://city-langfang.keytop.cn/city-consumer/consumer/plateForm/close/parkDetail"
                headers_lftc2 = {
                    "Host":"city-langfang.keytop.cn",
                    "Connection":"keep-alive",
                    "Content-Type":"application/json;charset=UTF-8",
                    "Accept":"application/json, text/plain, */*",
                    "Sec-Fetch-Site":"same-origin",
                    "Accept-Language":"zh-CN,zh-Hans;q=0.9",
                    "sourceChannel":"1",
                    "token":lftcyzm,
                    "Sec-Fetch-Mode":"cors",
                    "Origin":"https://city-langfang.keytop.cn",
                    "applicationId":"2",
                    "User-Agent":"Mozilla/5.0 (iPhone; CPU iPhone OS 18_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Mobile/15E148 MicroMessenger/8.0.49(0x18003137) NetType/WIFI Language/zh_CN",
                    "Referer":"https://city-langfang.keytop.cn/OrderDetail?carNo=%E5%86%80RQ4098&id=2b18f846e60d4569bcbe357b70f461d4&parkCode=202208190000&parkType=1",
                    
                    "Accept-Encoding":"gzip, deflate, br",
                    "Sec-Fetch-Dest":"empty",
                    "Cookie":"Login-Status=2"
                }
                data_lftc2 = {
                    "parkCode":tl,
                    "carNo":chepai,
                    "id":je
                }
                try:
                    r2 = requests.post(url=url_lftc2, headers=headers_lftc2, json=data_lftc2)
                    #r2 = requests.get(url=url_lftc2, headers=headers_lftc2)
                    r2.raise_for_status()
                except:
                    print(f"\n请求异常：{chepai}  {ptmc}\n")
                else:
                  r22 = r2.text
                  zp = re.findall('(?<=imgUrl\":\").*?(?=\")',r22)
                  if zp == []:
                    print
                  else:
                    zp = zp[0]
            text = f"平台：{ptmc}\n车牌：{chepai}\n地址：廊坊 {dz}\n入场：{sj}\n照片：{zp}\n\n"
            
            print(text)
            
            检测结果 = 发送检测(text, f"{ptmc}  {chepai}  {sj}")
            if 检测结果:
                print(检测结果)
######        沧州智慧     ######
        ptmc = "1110"
        cpsl = len(chepai)#车牌数量长度
        if cpsl == 7:
            cpys = 0#蓝牌
        if cpsl == 8:
            cpys = 4#绿牌
        url_沧州智慧 = f"https://www.czzhbc.com/member-client-inf/parking/cache/list/plate?plate={chepai1}&plateColor={cpys}"
        headers_沧州智慧 = {
            "Host":"www.czzhbc.com",
            "Connection":"keep-alive",
            #"X-Token":"code=;timestamp=1735920864325;signature=b5d621f74a919ef19c9d3b30d867858a1a8bae3e;",
            "content-type":"application/json",
            "X-Type":"wx-app",
            "Accept-Encoding":"gzip,compress,br,deflate",
            "User-Agent":uatou[random.randrange(0,585)].strip(),
            "Referer":"https://servicewechat.com/wx2da05e428f3fe8df/25/page-frame.html"
        }
        try:
            #r = requests.post(url=url_沧州智慧, headers=headers_沧州智慧, json=data_沧州智慧)
            r = requests.get(url=url_沧州智慧, headers=headers_沧州智慧)
            r.raise_for_status()
        except:
            print(f"\n请求异常：{chepai}  {ptmc}\n")
        else:
            r = r.text
            #print(f"沧州智慧\n{r}")
            dz = re.findall('(?<=stopName\":\").*?(?=\")',r)
            if dz == []:
                with open(rz100, "a", encoding="utf-8") as file:
                    file.write(f"{ptmc}-车牌：{chepai}=={r}\n\n")
            else:
                sj = re.findall('(?<=startTime\":\").*?(?=\")',r)
                lk = re.findall('(?<=parkingRecordCode\":\").*?(?=\")',r)
                tl = re.findall('(?<=actualParkingTime\":).*?(?=,)',r)
                地址 = dz[0] if dz != [] else "未知"
                时间 = sj[0] if sj != [] else "未知"
                离开 = lk[0] if lk != [] else "未知"
                停留 = tl[0] if tl != [] else "未知"
                # 秒数  转换?天?小时?分钟?秒
                m, s = divmod(int(停留), 60)#变量秒数,秒数
                h, m = divmod(m, 60)#转换分钟数
                d, h = divmod(h, 24)#转换天数+小时
                停留 = f"{d}天{h}时{m}分{s}秒"
                text = f"平台：{ptmc}-当前在场\n车牌：{chepai}\n地址：沧州市{地址}\n入场：{时间}\n停留：{停留}\n标题：{离开}\n\n"
                print(text)
                检测结果 = 发送检测(text, f"{ptmc}  {chepai}  {时间}")
                if 检测结果:
                    print(检测结果)
                    
        url_沧州智慧 = f"https://www.czzhbc.com/member-client-inf/arrear/list/plate?plate={chepai1}&plateColor={cpys}&parkingRecordSrc=0"
        headers_沧州智慧 = {
            "Host":"www.czzhbc.com",
            "Connection":"keep-alive",
           # "X-Token":"code=;timestamp=1735921325288;signature=e9c60b9970c947c536b970084043ffdad4e53d74;",
            "content-type":"application/json",
            "X-Type":"wx-app",
            "Accept-Encoding":"gzip,compress,br,deflate",
            "User-Agent":uatou[random.randrange(0,585)].strip(),
            "Referer":"https://servicewechat.com/wx2da05e428f3fe8df/25/page-frame.html"
        }
        try:
            #r = requests.post(url=url_沧州智慧, headers=headers_沧州智慧, json=data_沧州智慧)
            r = requests.get(url=url_沧州智慧, headers=headers_沧州智慧)
            r.raise_for_status()
        except:
            print(f"\n请求异常：{chepai}  {ptmc}\n")
        else:
            r = r.text
            #print(f"沧州智慧\n{r}")
            dz = re.findall('(?<=sectionName\":\").*?(?=\")',r)
            if dz == []:
                with open(rz100, "a", encoding="utf-8") as file:
                    file.write(f"{ptmc}-车牌：{chepai}=={r}\n\n")
            else:
                sj = re.findall('(?<=startTime\":\").*?(?=\")',r)
                lk = re.findall('(?<=endTime\":\").*?(?=\")',r)
                tl = re.findall('(?<=parkingTime\":).*?(?=,)',r)
                全部= ''
                if len(dz) >= 2:
                    if len(dz) == len(sj) == len(lk) == len(tl):
                        for i in range(len(dz)):
                            m = tl[i]
                            h, m = divmod(int(m), 60)#转换分钟数
                            d, h = divmod(h, 24)#转换天数+小时
                            停留 = f"{d}天{h}时{m}分"
                            全部 = f'{全部}地址：{dz[i]}\n入场：{sj[i]}\n离开：{lk[i]}\n停留：{停留}\n'
                    else:
                        for i in range(len(dz) - 1):
                            m = tl[i]
                            h, m = divmod(int(m), 60)#转换分钟数
                            d, h = divmod(h, 24)#转换天数+小时
                            停留 = f"{d}天{h}时{m}分"
                            全部 = f'{全部}地址：{dz[i]}\n入场：{sj[i]}\n离开：{lk[i]}\n停留：{停留}\n'
                地址 = dz[-1] if dz != [] else "未知"
                时间 = sj[-1] if sj != [] else "未知"
                离开 = lk[-1] if lk != [] else "未知"
                m = tl[-1] if tl != [] else "未知"
                h, m = divmod(int(m), 60)#转换分钟数
                d, h = divmod(h, 24)#转换天数+小时
                停留 = f"{d}天{h}时{m}分"
                text = f"平台：{ptmc}-路边历史\n车牌：{chepai}\n地址：{地址}\n入场：{时间}\n离开：{离开}\n停留：{停留}\n全部记录：\n{全部}\n\n"
                print(text)
                检测结果 = 发送检测(text, f"{ptmc}  {chepai}  {时间}")
                if 检测结果:
                    print(检测结果)
######      保定第二医院       ######
        ptmc = "1111"
        编码字符 = "o5BMt0jzBRC4Md9GGCrGwNhUshKEo5BMt0jzBRC4Md9GGCrGwNhUshKEo5BMt0jzBRC4Md9GGCrGwNhUshKEo5BMt0jzBRC4Md9GGCrGwNhUshKE"
        编码 = ""
        for i in range(26):
            编码 = f"{编码}{编码字符[random.randrange(0,len(编码字符))].strip()}"
        编码 = f"o5{编码}"
        #print(f"{sj10 + 1}")
        url_保定第二医院 = f"https://cloudpark.bluecardsoft.com/gateway/payment/innerpay/eulb/getchargeinfo"
        headers_保定第二医院 = {
            "Host":"cloudpark.bluecardsoft.com",
            "Accept":"application/json, text/javascript, */*; q=0.01",
            "X-Requested-With":"XMLHttpRequest",
            "Sec-Fetch-Site":"same-origin",
            "Accept-Language":"zh-CN,zh-Hans;q=0.9",
            "Accept-Encoding":"gzip, deflate, br",
            "Sec-Fetch-Mode":"cors",
            "Content-Type":"application/json",
            "Origin":"https://cloudpark.bluecardsoft.com",
            
            "User-Agent":uatou[random.randrange(0,585)].strip(),
            "Referer":"https://cloudpark.bluecardsoft.com/pay/index.html?p=201&type=1&app_id=wx391641b37486dad2&cloud=https://cloudpark.bluecardsoft.com/&page=pay/index.html&code=071RKT0007aDuT1ffi200UGOBI3RKT0e&state=weixin",
            "pId":"201",
            "Connection":"keep-alive",
            "Sec-Fetch-Dest":"empty",
            "Cookie":f"SERVERID=b7c34c35fab385243ece484a9b1055dc|{sj10}|{sj10 + 1}"
        }
        data_保定第二医院 = {
            "pId":"201",
            "plate":chepai,
            "uid":编码,
            "type":"1",
            "passageId":0
        }
        try:
            r = requests.post(url=url_保定第二医院, headers=headers_保定第二医院, json=data_保定第二医院)
            #r = requests.get(url=url_保定第二医院, headers=headers_保定第二医院)
            r.raise_for_status()
        except:
            print(f"\n请求异常：{chepai}  {ptmc}\n")
        else:
            r = r.text
            #print(f"保定第二医院\n{r}")
            dz = re.findall('(?<=parkName\":\").*?(?=\")',r)
            if dz == []:
                with open(rz100, "a", encoding="utf-8") as file:
                    file.write(f"{ptmc}-车牌：{chepai}=={r}\n\n")
            else:
                sj = re.findall('(?<=inTime\":\").*?(?=\")',r)
                lk = re.findall('(?<=imgName\":\").*?(?=\")',r)
                tl = re.findall('(?<=stopTimeTotal\":\").*?(?=\")',r)
                地址 = dz[0] if dz != [] else "未知"
                时间 = sj[0] if sj != [] else "未知"
                停留 = tl[0] if tl != [] else "未知"
                text = f"平台：{ptmc}\n车牌：{chepai}\n地址：{地址}\n入场：{时间}\n停留：{停留}\n\n"
                print(text)
                检测结果 = 发送检测(text, f"{ptmc}  {chepai}  {时间}")
                if 检测结果:
                    print(检测结果)
        """
######      小桩停车       ######
        ptmc = "1112"
        小桩ID = [
            "e3e7708d-a4d7-49ab-8458-f3261765ab5e",
            "5eefb4cb-3241-42a9-80bb-19d98653ae36",
            "33a6ccbc-d6eb-4b7c-a09a-c5dbe0bee82c",
            "ed5ef93b-a181-4f46-9110-4f55fb52ab70",
            "b39b9c53-79af-48d8-bb85-b608a9eaa874",
            "066e4886-bbfb-43b7-879c-03a6f98f3335",
            "205551fc-5ab1-4262-b9b5-bef0cc729c1d",
            "1332311f-93ca-4f1d-90a5-3573b7b6195a",
            "396babb7-4b5d-460e-9feb-7e5c513a0d06",
            "8f784f11-6f7b-4dc7-9eab-8d6857724bf7",
            "647c423c-2230-4434-b26f-394edaf1551e",
            "62f4c6ff-38f7-4cc0-979a-eae3fac71e9d",
            "d68eeefd-5a38-4c0f-86c4-6c053a1b249d",
            "b4d1f61b-3ea6-4a33-87ee-8fa85081ab83",
            "baa56e84-c463-4ee9-977d-8aeb18c5432f",
            "d6b83e32-babb-4cdd-a6ff-d00d7c07bcaf",
            "738ee31e-70b8-47bb-8d5d-f0b28cd94337"
        ]
        小桩ID = 小桩ID[random.randrange(0,len(小桩ID))]
        url_小桩停车 = f"https://share.xiaozhuanggx.com/api/parking/orderInformation/getByCarNo"
        headers_小桩停车 = {
            "Host":"share.xiaozhuanggx.com",
            "Connection":"keep-alive",
            "Authorization":"front",
            "Accept":"application/json, text/plain, */*",
            "Sec-Fetch-Site":"same-origin",
            "Accept-Language":"zh-CN,zh-Hans;q=0.9",
            "Accept-Encoding":"gzip, deflate, br",
            "Sec-Fetch-Mode":"cors",
            "Content-Type":"application/json;charset=utf-8",
            "Origin":"https://share.xiaozhuanggx.com",
            "User-Agent":uatou[random.randrange(0,585)].strip(),
            "Referer":"https://share.xiaozhuanggx.com/easy-payment?code=091PWc1w3aiN743YYH2w3lxNQq4PWc1e&state=1",
            "x-auth-token":小桩ID,
            "env":"wx",
            "device":"wx",
            "Sec-Fetch-Dest":"empty",
            
        }
        data_小桩停车 = {
            "carNo":chepai
        }
        try:
            r = requests.post(url=url_小桩停车, headers=headers_小桩停车, json=data_小桩停车)
            #r = requests.get(url=url_小桩停车, headers=headers_小桩停车)
            r.raise_for_status()
        except:
            print(f"\n请求异常：{chepai}  {ptmc}\n")
        else:
            r = r.text
            #print(f"小桩停车\n{r}")
            if "登录" in r:
                问题结果 = 发送问题(f"{小桩ID}小桩停车需要更新一下")
                if 问题结果:
                    print(问题结果)
            dz = re.findall('(?<=id\":\").*?(?=\")',r)
            if dz == []:
                with open(rz100, "a", encoding="utf-8") as file:
                    file.write(f"{ptmc}-车牌：{chepai}=={r}\n\n")
            else:
                dz1 = re.findall('(?<=parkingId\":\").*?(?=\")',r)
                地址 = dz[0] if dz != [] else "未知"
                地址1 = dz1[0] if dz1 != [] else "未知"
                sj = re.findall('(?<=scanComeTime\":\").*?(?=\")',r)
                url_小桩停车 = f"https://share.xiaozhuanggx.com/api/parking/orderInformation/countMoney"
                headers_小桩停车 = {
                    "Host":"share.xiaozhuanggx.com",
                    "Connection":"keep-alive",
                    "Authorization":"front",
                    "Accept":"application/json, text/plain, */*",
                    "Sec-Fetch-Site":"same-origin",
                    "Accept-Language":"zh-CN,zh-Hans;q=0.9",
                    "Accept-Encoding":"gzip, deflate, br",
                    "Sec-Fetch-Mode":"cors",
                    "Content-Type":"application/json;charset=utf-8",
                    "Origin":"https://share.xiaozhuanggx.com",
                    "User-Agent":uatou[random.randrange(0,585)].strip(),
                    "Referer":f"https://share.xiaozhuanggx.com/payment?id={地址}",
                    #"x-auth-token":小桩ID,
                    "env":"wx",
                    "device":"wx",
                    "Sec-Fetch-Dest":"empty",
                    
                }
                data_小桩停车 = {
                    "orderId":地址
                }
                try:
                    r = requests.post(url=url_小桩停车, headers=headers_小桩停车, json=data_小桩停车)
                    #r = requests.get(url=url_小桩停车, headers=headers_小桩停车)
                    r.raise_for_status()
                except:
                    print(f"\n请求异常：{chepai}  {ptmc}\n")
                else:
                    r = r.text
                    #print(f"小桩停车\n{r}")
                tl = re.findall('(?<=durationTime\":\").*?(?=\")',r)
                zp = re.findall('(?<=comePassImage\":\").*?(?=\")',r)
                照片 = zp[0] if zp != [] else "未知"
                url_小桩停车 = f"https://share.xiaozhuanggx.com/api/parking/carPark/get"
                headers_小桩停车 = {
                    "Host":"share.xiaozhuanggx.com",
                    "Connection":"keep-alive",
                    "Authorization":"front",
                    "Accept":"application/json, text/plain, */*",
                    "Sec-Fetch-Site":"same-origin",
                    "Accept-Language":"zh-CN,zh-Hans;q=0.9",
                    "Accept-Encoding":"gzip, deflate, br",
                    "Sec-Fetch-Mode":"cors",
                    "Content-Type":"application/json;charset=utf-8",
                    "Origin":"https://share.xiaozhuanggx.com",
                    "User-Agent":uatou[random.randrange(0,585)].strip(),
                    "Referer":f"https://share.xiaozhuanggx.com/payment?id={地址}",
                    #"x-auth-token":小桩ID,
                    "env":"wx",
                    "device":"wx",
                    "Sec-Fetch-Dest":"empty",
                    
                }
                data_小桩停车 = {
                    "parkingId":地址1
                }
                try:
                    r = requests.post(url=url_小桩停车, headers=headers_小桩停车, json=data_小桩停车)
                    #r = requests.get(url=url_小桩停车, headers=headers_小桩停车)
                    r.raise_for_status()
                except:
                    print(f"\n请求异常：小桩停车")#{chepai}  {ptmc}\n")
                else:
                    r = r.text
                    #print(f"小桩停车\n{r}")
                dz = re.findall('(?<=address\":\").*?(?=\")',r)
                dz1 = re.findall('(?<=propertyName\":\").*?(?=\")',r)
                dz2 = re.findall('(?<=contactName\":\").*?(?=\")',r)
                jd = re.findall('(?<=longitude\":).*?(?=,)',r)
                wd = re.findall('(?<=latitude\":).*?(?=,)',r)
                地址 = dz[0] if dz != [] else "未知"
                地址1 = dz1[0] if dz1 != [] else "未知"
                地址2 = dz2[0] if dz2 != [] else "未知"
                时间 = sj[0] if sj != [] else "未知"
                停留 = tl[0] if tl != [] else "未知"
                经度 = jd[0] if jd != [] else "未知"
                纬度 = wd[0] if wd != [] else "未知"
                text = f"平台：{ptmc}\n车牌：{chepai}\n地址：{地址2}\n地址：{地址1}\n地址：{地址}\n入场：{时间}\n停留：{停留}\n照片：https://parking-camera-image.oss-cn-qingdao.aliyuncs.com/{照片}\n经纬度：{经度},{纬度}\n\n"
                print(text)
                检测结果 = 发送检测(text, f"{ptmc}  {chepai}  {时间}")
                if 检测结果:
                    print(检测结果)
        """
    ##########    臻泊停车   #######
        ptmc = "臻泊停车1113"
        url_臻泊停车 = f"https://park.zhenbokeji.com/yunapi/monthlyCard/search?carNumber={chepai1}"
        headers_臻泊停车 = {
            "Host":"park.zhenbokeji.com",
            "Sec-Fetch-Site":"same-origin",
            "Connection":"keep-alive",
            "Sec-Fetch-Mode":"cors",
            "Accept":"application/json, text/plain, */*",
            "User-Agent":uatou[random.randrange(0,585)].strip(),
            "Accept-Language":"zh-CN,zh-Hans;q=0.9",
            "Sec-Fetch-Dest":"empty",
            #"Accept-Encoding":"gzip, deflate, br"
        }
        try:
            #r = requests.post(url=url_臻泊停车, headers=headers_臻泊停车, json=data_臻泊停车)
            data = requests.get(url=url_臻泊停车, headers=headers_臻泊停车)
            data.raise_for_status()
        except:
            print(f"\n请求异常：臻泊停车")#{chepai}  {ptmc}\n")
        else:
            data = data.text
            if "parkName" not in data:
                with open(rz100, "a", encoding="utf-8") as file:
                    file.write(f"{ptmc}-车牌：{chepai}=={data}\n\n")
            else:
                inTime = re.findall(r'"utime"\s*:\s*([^,]+)', data)
                parkName = re.findall(r'"parkName"\s*:\s*"([^"]+)"', data)
                stopTime = re.findall(r'"edate"\s*:\s*([^,]+)', data)
                beizhu = re.findall(r'"name"\s*:\s*"([^"]+)"', data)
                
                inTime = datetime.datetime.fromtimestamp(int(inTime[-1][0:10])) if inTime != [] and len(inTime[-1]) >= 10 else "未知时长"
                parkName = parkName[0] if parkName else "未知车场"
                stopTime = datetime.datetime.fromtimestamp(int(stopTime[-1][0:10])) if stopTime != [] and len(stopTime[-1]) >= 10 else "未知时长"
                beizhu = beizhu[0] if beizhu else "未知备注"
                data = re.findall(r'"\s*:\s*"([^"]+)"', data)
                text = f"平台：{ptmc}\n车牌：{chepai}\n地址：{parkName}\n入场：{inTime}\n停留：{stopTime}\n备注：{beizhu}\n整体：\n{data}\n\n"
                print(text)
                检测结果 = 发送检测(text, f"{ptmc}  {chepai}  {inTime}")
                if 检测结果:
                    print(检测结果)
        """
######     唐山智慧        ######
        ptmc = "唐山智慧"
        plate_color = 2 if len(chepai) == 8 else 0
        url_唐山智慧 = f"https://aipark.xctzhbc.com/app/2.0//order/getCarDebtList"
        headers_唐山智慧 = {
            "Host":"aipark.xctzhbc.com",
            "Connection":"keep-alive",
            #"Content-Length":"62",
            "Session-Id":"",
            "content-type":"application/x-www-form-urlencoded",
            "source":"applet",
            "Accept-Encoding":"gzip,compress,br,deflate",
            "User-Agent":uatou[random.randrange(0,585)].strip(),
            "Referer":"https://servicewechat.com/wxe09bb16fa9a959cb/35/page-frame.html"
        }
        data_唐山智慧 = f"plateNumber={chepai1}&plateColor={plate_color}&pageNum=1&pageSize=10"
 
        try:
            r = requests.post(url=url_唐山智慧, headers=headers_唐山智慧, data=data_唐山智慧)
            #r = requests.get(url=url_唐山智慧, headers=headers_唐山智慧)
            r.raise_for_status()
        except:
            print(f"\n请求异常：唐山智慧")#{chepai}  {ptmc}\n")
        else:
            data = r.text
            if "parkAddress" not in data:
                with open(rz100, "a", encoding="utf-8") as file:
                    file.write(f"{ptmc}-车牌：{chepai}=={data}\n\n")
            else:
                inTime = re.findall(r'"entryTime"\s*:\s*"([^"]+)"', data)
                parkName = re.findall(r'"parkAddress"\s*:\s*"([^"]+)"', data)
                stopTime = re.findall(r'"parkTime"\s*:\s*"([^"]+)"', data)
                beizhu = re.findall(r'"longitude"\s*:\s*([^,]+)', data)
                beizhu1= re.findall(r'"latitude"\s*:\s*([^}]+)', data)
                
                inTime = inTime[0] if inTime else "未知时间"
                parkName = parkName[0] if parkName else "未知车场"
                stopTime = stopTime[0] if stopTime else "未知停留"
                beizhu = beizhu[0] if beizhu else "未知备注"
                beizhu1 = beizhu1[0] if beizhu1 else "未知备注"
                text = f"平台：{ptmc}\n车牌：{chepai}\n地址：{parkName}\n入场：{inTime}\n停留：{stopTime}\n备注：https://uri.amap.com/marker?markers={beizhu[0:3]}.{beizhu[3:]},{beizhu1[0:2]}.{beizhu1[2:]}&src=uriapi&innersrc=uriapi\n"
                print(text)
                检测结果 = 发送检测(text, f"{ptmc}  {chepai}  {inTime}")
                if 检测结果:
                    print(检测结果)
        """
######       立码停车      ######
        ptmc = "立码停车"
        vehicle = chepai
        url = f'https://park.lmtc.zmzncs.com/lmtc-client-a/a/rode/side/unlogin/orders'
        headers = {
            'Host': 'park.lmtc.zmzncs.com',
            'Connection': 'keep-alive',
            #'Content-Length': '25',
            'content-type': 'application/json',
            'Accept-Encoding': 'gzip,compress,br,deflate',
            'User-Agent': uatou[random.randrange(0,585)].strip(),
            'Referer': 'https://servicewechat.com/wx3069280b94304887/425/page-frame.html',
        }
        json = {
            "carNumber":chepai
        }
        try:
            data = requests.post(url=url, headers=headers, json=json)
            data.raise_for_status()
        except:
            print(f"\n请求异常：立码停车")#{chepai}  {ptmc}\n")
        else:
            data = data.text
            #print(f"名称\n{data}")
            if '"inTime":0' in data:
                with open(rz100, "a", encoding="utf-8") as file:
                    file.write(f"{ptmc}-车牌：{chepai}=={data}\n\n")
            else:
                inTime = re.findall(r'"inTime"\s*:\s*([^,]+)', data)
                parkName = re.findall(r'"parkName"\s*:\s*"([^"]+)"', data)
                stopTime = re.findall(r'"outTime"\s*:\s*([^,]+)', data)
                beizhu = re.findall(r'"entryPicture"\s*:\s*"([^"]+)"', data)
                zhengti = ""
                zuixiao = sorted([len(beizhu), len(stopTime), len(parkName), len(inTime)])
                if zuixiao[0] >= 2:
                    for i in range(zuixiao[0]):
                        stopTime1 = "当前在场" if stopTime[i] == "null" else f'{时分秒(int(stopTime[i])-int(inTime[i]))}'
                        zhengti = f'{zhengti}\n场所: {parkName[i]}\n入场: {datetime.datetime.fromtimestamp(int(inTime[i]))}\n停留: {stopTime1}\n备注: {beizhu[i]}\n'
                inTime = inTime[0] if inTime else "未知时间"
                parkName = parkName[0] if parkName else "未知车场"
                stopTime = stopTime[0] if stopTime else "未知停留"
                stopTime = "当前在场" if stopTime == "null" else 时分秒(int(stopTime)-int(inTime))
                beizhu = beizhu[0] if beizhu else "未知备注"
                
                text = f"平台：{ptmc}\n车牌：{chepai}\n地址：{parkName}\n入场：{datetime.datetime.fromtimestamp(int(inTime))}\n停留：{stopTime}\n备注：{beizhu}\n整体：{zhengti}\n"
                print(text)
                检测结果 = 发送检测(text, f"{ptmc}  {chepai}  {datetime.datetime.fromtimestamp(int(inTime))}")
                if 检测结果:
                    print(检测结果)
######       邢台众智      ######
        ptmc = "邢台众智"
        vehicle = chepai
        #sj13 = str(int(time.time() * 1000))
        #编码urllib.parse.quote(vehicle)
        plate_color = 3 if len(vehicle) == 8 else 1
        url = f'https://admin.zztcparking.cn/onet-app/prepayment/quickPayment/get/orders'
        headers = {
            'Host': 'admin.zztcparking.cn',
            'Connection': 'keep-alive',
            #'Content-Length': '74',
            'content-type': 'application/json',
            'tenantId': '2',
            'authKey': '',
            'apptype': '2',
            'Accept-Encoding': 'gzip,compress,br,deflate',
            'User-Agent': uatou[random.randrange(0,585)].strip(),
            'Referer': 'https://servicewechat.com/wxbba1a76007e4c0ca/5/page-frame.html',
        }
        json = {
            "current":1,
            "size":10,
            "parameter":{
            "plateColor":plate_color,
            "plateNo":vehicle
            }
        }
        try:
            data = requests.post(url=url, headers=headers, json=json)
            data.raise_for_status()
        except:
            print(f"\n请求异常：邢台众智")#{chepai}  {ptmc}\n")
        else:
            data = data.text
            #print(f"邢台众智\n{vehicle}{data}")
            if "ccmc" not in data:
                with open(rz100, "a", encoding="utf-8") as file:
                    file.write(f"{ptmc}-车牌：{chepai}=={data}\n\n")
            else:
                inTime = re.findall(r'"rwsj"\s*:\s*([^,]+)', data)
                parkName = re.findall(r'"ccmc"\s*:\s*"([^"]+)"', data)
                stopTime = re.findall(r'"lwsj"\s*:\s*([^,]+)', data)
                beizhu = re.findall(r'"tcsc"\s*:\s*([^,]+)', data)
                
                kb = []
                zuixiao = sorted([len(beizhu), len(stopTime), len(parkName), len(inTime)])
                if zuixiao[0] >= 2:
                    for i in range(zuixiao[0]):
                        kb.append(f'入场: {datetime.datetime.fromtimestamp(int(inTime[i]))}\n停留: {datetime.datetime.fromtimestamp(int(stopTime[i]))}\n备注: {时分秒(int(beizhu[i]))}\n场所: 邢台市-{parkName[i]}\n')
                
                kb = sorted(kb,reverse=True)
                zhengti = ""
                for i in range(len(kb)):
                    zhengti = f"{zhengti}\n{kb[i]}\n"
                    
                inTime = sorted(inTime,reverse=True)
                stopTime = sorted(stopTime,reverse=True)
                inTime = inTime[0] if inTime else 0
                parkName = parkName[0] if parkName else "未知车场"
                stopTime = stopTime[0] if stopTime else 0
                beizhu = beizhu[0] if beizhu else "未知备注"
                data = re.findall(r'"\s*:\s*"([^"]+)"', data)
                if int(time.mktime(time.localtime(time.time())))-int(stopTime) <= 60:
                    dqsj = "当前在场"
                else:
                    dqsj = "历史记录"
                text = f"平台：{ptmc}-{dqsj}\n车牌：{chepai}\n入场：{datetime.datetime.fromtimestamp(int(inTime))}\n停留：{datetime.datetime.fromtimestamp(int(stopTime))}\n\n全部记录：\n{zhengti}\n"
                print(text)
                检测结果 = 发送检测(text, f"{ptmc}  {chepai}  {inTime}")
                if 检测结果:
                    print(检测结果)
                    
    print(f"第11 河北1-15-第{xhcs}遍运行结束,等待{xhjg}秒继续")
    time.sleep(xhjg)
  print(f"第11 河北15个结束")

def xc12():
  
  xhcs = 0   #循环次数
  xhjg = xhjg1 * 60#设置分钟数
  for i in range(xhzs):  #循环次数设置
    xhcs = xhcs + 1
    for chepai in 列表车牌:
        chepai1 = urllib.parse.quote(chepai)
        #a=random.randrange(1,3)
        #time.sleep(a)#强制等待
        with open(TZrz0, "r", encoding="utf-8") as tzrz:
            tzrz = tzrz.readlines()[-1].strip()
            if tzrz == "停止":
                sys.exit()#停止运行
            while tzrz == "暂停":
                time.sleep(60)
                with open(TZrz0, "r", encoding="utf-8") as tzrz:
                    tzrz = tzrz.readlines()[-1].strip()
        sj10 = (int(time.mktime(time.localtime(time.time()))))#时间戳
        sj13=random.randrange(100,333)#随礼3位数
        sj13 = f"{sj10}{sj13}"  #13位时间戳组合
######     天津正安停车        ######
        ptmc = "121"
        dqsj = time.strftime('%Y-%m-%d+%H:%M:%S',time.localtime(time.time()))
        dqsj = f"{dqsj[0:13]}%3A{dqsj[14:16]}%3A{dqsj[17:19]}"
        url_tjzatc1 = f"http://tjgz.puzek.com/Account/GetOweFeeList"
        headers_tjzatc1 = {
            "Host":"tjgz.puzek.com",
            "Accept":"application/json, text/javascript, */*; q=0.01",
            "X-Requested-With":"XMLHttpRequest",
            "Accept-Language":"zh-CN,zh-Hans;q=0.9",
            "Accept-Encoding":"gzip, deflate",
            "Content-Type":"application/x-www-form-urlencoded; charset=UTF-8",
            "Origin":"http://tjgz.puzek.com",
            "User-Agent":"Mozilla/5.0 (iPhone; CPU iPhone OS 18_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Mobile/15E148 MicroMessenger/8.0.49(0x18003137) NetType/4G Language/zh_CN",
            "Connection":"keep-alive",
            "Referer":f"http://tjgz.puzek.com/Account/OweList?plateNum={chepai1}&plateColor=%E8%93%9D",
            
            #"Cookie":"ASP.NET_SessionId=xk5oboxob0g0ridbd2jmrmcm"
        }
        sjh=random.randrange(1000,9999)
        sjh1=random.randrange(1000,9999)
        sjh2=random.randrange(0,9)
        data_tjzatc1 = f"tele=13{sjh2}{sjh}{sjh1}&platenum={chepai1}&startTime=2014-01-01+00%3A00%3A00&endTime={dqsj}&plateNumColor="
        try:
            r1 = requests.post(url=url_tjzatc1, headers=headers_tjzatc1, data=data_tjzatc1)
            #r1 = requests.get(url=url_tjzatc1, headers=headers_tjzatc1)
            r1.raise_for_status()
        except:
            print(f"\n请求异常：{chepai}  {ptmc} \n")
        else:
          r11 = r1.text
          #print(r11)
          dz = re.findall('(?<=StreetName\":\").*?(?=\")',r11)
          if dz == []:
            with open(rz100, "a", encoding="utf-8") as file:
                file.write(f"{ptmc}-车牌：{chepai}=={r11}\n\n")
          else:
            dz = dz[0]
            dz1 = re.findall('(?<=StationName\":\").*?(?=\")',r11)
            if dz1 == []:
                dz1 = "未知"
            else:
                dz1 = dz1[0]
            sj = re.findall('(?<=StartTime\":\").*?(?=\")',r11)
            if sj == []:
                sj = "时间未知"
            else:
                sj = sj[0]
            tl = re.findall('(?<=CloseTime\":\").*?(?=\")',r11)
            if tl == []:
                tl = "时间未知"
            else:
                tl = tl[0]
            je = re.findall('(?<=ParkCode\":\").*?(?=\")',r11)
            if je == []:
                je = "未知金额"
            else:
                je = je[0]
            dz2 = re.findall('(?<=DistrictName\":\").*?(?=\")',r11)
            if dz2 == []:
                dz2 = "未知"
            else:
                dz2 = dz2[0]
            text = f"平台：{ptmc}\n车牌：{chepai}\n地址：{dz2}-{dz}-{dz1}\n入场：{sj}\n离开：{tl}\n车位：{je}\n\n"
            
            print(text)
            
            检测结果 = 发送检测(text, f"{ptmc}  {chepai}  {sj}")
            if 检测结果:
                print(检测结果)
            
    
        sj = (int(time.mktime(time.localtime(time.time()))))
        sj13=random.randrange(100,333)
        sj = f"{sj}{sj13}"  #13位时间戳
        #print("时间戳====",sj)
###         天津公众           #####        
        ptmc = "122"
        url_tianjingz = f"https://www.tjxqtc.cn/iparkingapi/WechatMiniProgram/queryParkingRecord"
        headers_tianjingz = {
          "Host":"www.tjxqtc.cn",
          "Connection":"keep-alive",
          "Accept-Encoding":"gzip,compress,br,deflate",
          "User-Agent":"Mozilla/5.0 (iPhone; CPU iPhone OS 17_3 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Mobile/15E148 MicroMessenger/8.0.18(0x1800123f) NetType/WIFI Language/zh_CN",
          "Content-Type":"application/json"
        }
        json_tianjingz = {
          "plateNo" : chepai,
          "sessionId" : "51bbcc9789fe4d05b1351473601d4c4b",
          "parkNo" : ""
        }
        try:
            r1 = requests.post(url=url_tianjingz, headers=headers_tianjingz, json=json_tianjingz)
            #print(r1.text)
            r1.raise_for_status()
        except:
            print(f"\n请求异常：{chepai}  {ptmc} \n")
        else:
          r12 = r1.text
          msg = (re.findall(r"(?<=message\":\").*?(?=\")", r12))
          if msg != []:
              msg = msg[0]
              msg = msg[0:4]
          if msg == "系统错误":
              print
          else:
            if msg == "未找到停":
                with open(rz100, "a", encoding="utf-8") as file:
                    file.write(f"天津公众-车牌：{chepai}=={r12}\n\n")
            elif msg != []:
              url_tianjingz2 = f"https://www.tjxqtc.cn/iparkingapi/appealApply/queryDodgedRecordForRepay"
              json_tianjingz2 = {
                  "plateNo" : chepai,
                  "sessionId" : "51bbcc9789fe4d05b1351473601d4c4b"
              }
              try:
                r2 = requests.post(url=url_tianjingz2, headers=headers_tianjingz, json=json_tianjingz2)
                r2.raise_for_status()
              except:
                print(f"\n请求异常：{chepai}  {ptmc}\n")
              else:
                r22 = r2.text
                text = f"平台：天津公众\n车牌：{chepai}\n一：{r12}\n二：{r22}\n\n\n"
                
                print(text)
                检测结果 = 发送检测(text, f"{ptmc}  {chepai}  {r12}")
                if 检测结果:
                    print(检测结果)
                
        ptmc = "122-2"
        url_tianjingz3 = f"https://tj.crrc-parking.cc/processor/UserPayApi/UserPay/GetOweLst?Carno={chepai}&Appid=wx07116ec2393eae26"
        headers_tianjingz3 = {
          "Host":"tj.crrc-parking.cc",
          "Connection":"keep-alive",
          "Accept-Encoding":"gzip,compress,br,deflate",
          "User-Agent":"Mozilla/5.0 (iPhone; CPU iPhone OS 17_3 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Mobile/15E148 MicroMessenger/8.0.18(0x1800123f) NetType/WIFI Language/zh_CN",
          "Content-Type":"application/json"
        }
        try:
            r3 = requests.get(url=url_tianjingz3, headers=headers_tianjingz3)
          #print(r1.text)
            r3.raise_for_status()
        except:
            print(f"\n请求异常：{chepai}  {ptmc} \n{r3.text}\n")
        else:
          r32 = r3.text
          msg = (re.findall(r"(?<=MainStr\":\").*?(?=\")", r32))
          if msg == []:
              with open(rz100, "a", encoding="utf-8") as file:
                  file.write(f"天津路内-车牌：{chepai}\n\n")
          else:
            msg = msg[0]
            if msg == chepai:
              dz = (re.findall(r"(?<=PName\":\").*?(?=\")", r32))
              lc = (re.findall(r"(?<=AddTime\":\").*?(?=\")", r32))
              sj = (re.findall(r"(?<=InTime\":\").*?(?=\")", r32))
              全部 = ""
              if len(dz) == len(sj) == len(lc): 
                for i in range(len(dz)):
                    地址 = dz[i] if dz != [] else "未知"
                    时间 = sj[i] if sj != [] else "未知"
                    离开 = lc[i] if lc != [] else "未知"
                    全部 = f"地址：{地址}\n入场：{时间}\n离开：{离开}\n{全部}"
              PpkId = (re.findall(r"(?<=PpkId\":\").*?(?=\")", r32))
              if dz == []:
                  print
              else:
                  dz = dz[0]
              if sj ==[]:
                  sj ="时间未知"
              else:
                  sj = sj[0]
              if lc == []:
                  print
              else:
                  lc = lc[0]
              if PpkId == []:
                  print
              else:
                PpkId = PpkId[0]
                url_tianjingz4 = f"https://tj.crrc-parking.cc/UserPayApi/OtherApi/GetCarinoutImg?CjOrderNum={PpkId}&Appid=wx07116ec2393eae26"
                try:
                    r4 = requests.get(url=url_tianjingz4, headers=headers_tianjingz3)
                    r4.raise_for_status()
                except:
                    print(f"\n请求异常：{chepai}  {ptmc}\n")
                else:
                  r42 = r4.text
                  r42 = r42.replace('\\','')
                  zp = (re.findall(r"(?<=imageFile\":\").*?(?=\")", r42))
                  if zp == []:
                      print
                  else:
                      zp = zp[0]
              text = f"平台：天津路内\n车牌：{chepai}\n地址：{dz}\n入场：{sj}\n离场：{lc}\n照片：https://tjgzcrrcobs.crrc-parking.cc/{zp}\n\n全部记录：\n{全部}\n\n"
              
              print(text)
              
              检测结果 = 发送检测(text, f"{ptmc}  {chepai}  {sj}")
              if 检测结果:
                  print(检测结果)
              
    
        sj0 = (int(time.mktime(time.localtime(time.time()))))
        #sj13=random.randrange(100,333)
        #sj0 = f"{sj0}{sj13}"  #13位时间戳
######    天津津亭         ######
        ptmc = "123"
        url_tjjt1 = f"https://tjsmartparking.com/ctfo-park-cloud-app-lnw/carManage/myCar/carPageList"
        headers_tjjt1 = {
            "Host":"tjsmartparking.com",
            "Connection":"keep-alive",
            
            "token":tjjt,
            "content-type":"application/json",
            "channel":"wx",
            "Accept-Encoding":"gzip,compress,br,deflate",
            "User-Agent":"Mozilla/5.0 (iPhone; CPU iPhone OS 17_3 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Mobile/15E148 MicroMessenger/8.0.49(0x18003137) NetType/4G Language/zh_CN",
            "Referer":"https://servicewechat.com/wxb16fe060acef1102/45/page-frame.html"
        }
        data_tjjt1 = {
            "pageNo":1,
            "pageSize":100
        }
        try:
            r1 = requests.post(url=url_tjjt1, headers=headers_tjjt1, json=data_tjjt1)
            #r1 = requests.get(url=url_tjjt1, headers=headers_tjjt1)
            r1.raise_for_status()
        except:
            print(f"\n请求异常：{chepai}  {ptmc} \n")
        else:
          r11 = r1.text
          message = (re.findall(r"(?<=message\":\").*?(?=\")", r11))
          message = message[0]
          if message == "token无效":
            text = f"天津津亭需要更新---天津津亭更新一下\n导致整个xc12全部停止"
            问题结果 = 发送问题(text)
            if 问题结果:
                print(问题结果)
            sys.exit()#停止运行
          url_tjjt2 = f"https://tjsmartparking.com/ctfo-park-cloud-app-lnw/coupon/showCouponList"
          headers_tjjt2 = {
            "Host":"tjsmartparking.com",
            "Connection":"keep-alive",
            
            "token":tjjt,
            "content-type":"application/json",
            "channel":"wx",
            "Accept-Encoding":"gzip,compress,br,deflate",
            "User-Agent":"Mozilla/5.0 (iPhone; CPU iPhone OS 17_3 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Mobile/15E148 MicroMessenger/8.0.49(0x18003137) NetType/4G Language/zh_CN",
            "Referer":"https://servicewechat.com/wxb16fe060acef1102/45/page-frame.html"
          }
          data_tjjt2 = {
              "phoneNum":"19930222558"
          }
          try:
              r2 = requests.post(url=url_tjjt2, headers=headers_tjjt2, json=data_tjjt2)
              #r2 = requests.get(url=url_tjjt2, headers=headers_tjjt2)
              r2.raise_for_status()
          except:
                print(f"\n请求异常：{chepai}  {ptmc}\n")
          else:
            r22 = r2.text
            url_tjjt3 = f"https://tjsmartparking.com/parkApi/ctfo-park-cloud-app-lnw/payManage/orderPay/helpPay"
            headers_tjjt3 = {
                "Host":"tjsmartparking.com",
                #"phoneModel":"Mozilla/5.0 (iPhone; CPU iPhone OS 17_3 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Mobile/15E148 MicroMessenger/8.0.49(0x18003137) NetType/4G Language/zh_CN miniProgram/wxb16fe060acef1102",
                "Accept":"application/json, text/plain, */*",
                "channel":"wx",
                "Sec-Fetch-Site":"same-origin",
                "Accept-Language":"zh-CN,zh-Hans;q=0.9",
                "Accept-Encoding":"gzip, deflate, br",
                "Sec-Fetch-Mode":"cors",
                "token":tjjt,
                "Origin":"https://tjsmartparking.com",
                "User-Agent":"Mozilla/5.0 (iPhone; CPU iPhone OS 17_3 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Mobile/15E148 MicroMessenger/8.0.49(0x18003137) NetType/4G Language/zh_CN",
                #"Referer":"https://tjsmartparking.com/parkingWeb/behalfPayResult?params=%7B%22searchType%22%3A1,%22keywords%22%3A%22%E6%B5%99B0A442%22,%22isXny%22%3Afalse,%22isTemporary%22%3Atrue%7D",
                
                "Connection":"keep-alive",
                "Content-Type":"application/json;charset=utf-8",
                "Sec-Fetch-Dest":"empty"
            }
            data_tjjt3 = {
                "pageQuery":{"pageNo":1,
                "pageSize":500},
                "plateNo":chepai
            }
            try:
                r3 = requests.post(url=url_tjjt3, headers=headers_tjjt3, json=data_tjjt3)
                #r3 = requests.get(url=url_tjjt3, headers=headers_tjjt3)
                r3.raise_for_status()
            except:
                  print(f"\n请求异常：{chepai}  {ptmc}\n")
            else:
              r33 = r3.text
              #print(r33)
              dz = (re.findall(r"(?<=parkName\":\").*?(?=\")", r33))
              if dz == []:
                  with open(rz100, "a", encoding="utf-8") as file:
                      file.write(f"{ptmc}-车牌：{chepai}\n车牌号：{chepai}{r33}\n\n")
              else:
                dz = dz[0]
                sj = (re.findall(r"(?<=parkingStartTime\":\").*?(?=\")", r33))
                if sj ==[]:
                    sj = "时间未知"
                else:
                    sj = sj[0]
                lc = (re.findall(r"(?<=parkingEndTime\":\").*?(?=\")", r33))
                if lc == []:
                    print
                else:
                    lc = lc[0]
                text = f"平台：{ptmc}\n车牌：{chepai}\n地址：{dz}\n入场：{sj}\n停留：{lc}\n\n"
                
                print(text)
                
                检测结果 = 发送检测(text, f"{ptmc}  {chepai}  {sj}")
                if 检测结果:
                    print(检测结果)
                
    
        sj0 = (int(time.mktime(time.localtime(time.time()))))
        #sj13=random.randrange(100,333)
        #sj0 = f"{sj0}{sj13}"  #13位时间戳
######      天津智联       ######
        ptmc = "124"
        url_tjzl1 = f"https://uniapp.zhilian-tj.com/uniapp/2.0/order/getCarDebtList"
        headers_tjzl1 = {
            "Host":"uniapp.zhilian-tj.com",
            "Connection":"keep-alive",
            
            "Session-Id":"",
            "content-type":"application/x-www-form-urlencoded",
            "source":"applet",
            "Accept-Encoding":"gzip,compress,br,deflate",
            "User-Agent":"Mozilla/5.0 (iPhone; CPU iPhone OS 17_3 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Mobile/15E148 MicroMessenger/8.0.49(0x18003137) NetType/WIFI Language/zh_CN",
            "Referer":"https://servicewechat.com/wxaea5ecd2f5da65e1/1/page-frame.html"
        }
        data_tjzl1 = f"plateNumber={chepai1}&plateColor=0&pageNum=1&pageSize=100"
        try:
            r1 = requests.post(url=url_tjzl1, headers=headers_tjzl1, data=data_tjzl1)
            #r1 = requests.get(url=url_tjzl1, headers=headers_tjzl1)
            r1.raise_for_status()
        except:
            print(f"\n请求异常：{chepai}  {ptmc} \n")
        else:
          r11 = r1.text
          dz = re.findall('(?<=parkAddress\":\").*?(?=\")',r11)
          if dz == []:
              with open(rz100, "a", encoding="utf-8") as file:
                  file.write(f"{ptmc}-车牌：{chepai}=={r11}\n\n")
          else:
            dz = dz[0]
            sj = re.findall('(?<=entryTime\":\").*?(?=\")',r11)
            if sj == []:
                sj = "时间未知"
            else:
                sj = sj[0]
            jd = re.findall('(?<=longitude\":).*?(?=\,)',r11)
            if jd == []:
                print
            else:
                jd = jd[0]
                jd1 = jd[0:3]
                jd2 = jd[3:]
                jd = f"{jd1}.{jd2}"
            wd = re.findall('(?<=latitude\":).*?(?=\})',r11)
            if wd == []:
                print
            else:
                wd = wd[0]
                wd1 = wd[0:2]
                wd2 = wd[2:]
                wd = f"{wd1}.{wd2}"
            text = f"平台：{ptmc}\n车牌：{chepai}\n地址：{dz}\n入场：{sj}\n经纬度：{jd},{wd}\n"
            
            print(text)
            
            检测结果 = 发送检测(text, f"{ptmc}  {chepai}  {sj}")
            if 检测结果:
                print(检测结果)
            
    
        sj0 = (int(time.mktime(time.localtime(time.time()))))
        #sj13=random.randrange(100,333)
        #sj0 = f"{sj0}{sj13}"  #13位时间戳
######       天津智享      ######
        ptmc = "125"
        url_tjzxtc1 = f"https://uniapp.tjsztkj.com/uniapp/2.0/order/getCarDebtList"
        headers_tjzxtc1 = {
            "Host":"uniapp.tjsztkj.com",
            "Connection":"keep-alive",
            
            "Session-Id":"",
            "content-type":"application/x-www-form-urlencoded",
            "source":"applet",
            "Accept-Encoding":"gzip,compress,br,deflate",
            "User-Agent":"Mozilla/5.0 (iPhone; CPU iPhone OS 17_3 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Mobile/15E148 MicroMessenger/8.0.49(0x18003137) NetType/WIFI Language/zh_CN",
            "Referer":"https://servicewechat.com/wxba8ecb2410450cdd/5/page-frame.html"
        }
        data_tjzxtc1 = f"plateNumber={chepai1}&plateColor=0&pageNum=1&pageSize=100"
        try:
            r1 = requests.post(url=url_tjzxtc1, headers=headers_tjzxtc1, data=data_tjzxtc1)
            #r1 = requests.get(url=url_tjzxtc1, headers=headers_tjzxtc1)
            r1.raise_for_status()
        except:
            print(f"\n请求异常：{chepai}  {ptmc} \n")
        else:
          r11 = r1.text
          #print(r11)
          parkRecordId = re.findall('(?<=parkRecordId\":\").*?(?=\")',r11)
          if parkRecordId == []:
              with open(rz100, "a") as file:
                  file.write(f"{ptmc}\n车牌号：{chepai}{r11}\n\n")
          else:
            parkRecordId = parkRecordId[0]
            url_tjzxtc2 = f"https://uniapp.tjsztkj.com/uniapp/2.0/parkrecord/getById?parkRecordId={parkRecordId}&recordCode="
            headers_tjzxtc2 = {
              "Host":"uniapp.tjsztkj.com",
              "Connection":"keep-alive",
              #"Session-Id":"40ed2bc518602c24253cc1bf5006ff7e",
              "content-type":"application/json",
              "source":"applet",
              "Accept-Encoding":"gzip,compress,br,deflate",
              "User-Agent":"Mozilla/5.0 (iPhone; CPU iPhone OS 17_3 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Mobile/15E148 MicroMessenger/8.0.49(0x18003137) NetType/WIFI Language/zh_CN",
              "Referer":"https://servicewechat.com/wxba8ecb2410450cdd/5/page-frame.html"
            }
            #r2 = requests.post(url=url_tjzxtc2, headers=headers_tjzxtc2, json=data_tjzxtc2)
            try:
                r2 = requests.get(url=url_tjzxtc2, headers=headers_tjzxtc2)
                r2.raise_for_status()
            except:
                print(f"\n请求异常：{chepai}  {ptmc}\n")
            else:
              r22 = r2.text
              dz = re.findall('(?<=parkName\":\").*?(?=\")',r22)
              if dz == []:
                  print
              else:
                  dz = dz[0]
              dz1 = re.findall('(?<=parkAddress\":\").*?(?=\")',r22)
              if dz1 == []:
                  print
              else:
                  dz1 = dz1[0]
              sj = re.findall('(?<=entryTime\":\").*?(?=\")',r22)
              if sj == []:
                  sj = "时间未知"
              else:
                  sj = sj[0]
              tl = re.findall('(?<=parkTime\":\").*?(?=\")',r22)
              if tl == []:
                  print
              else:
                  tl = tl[0]
              url_tjzxtc3 = f"https://uniapp.tjsztkj.com/uniapp/2.0/parkrecord/getGEnterExitPhotos/{parkRecordId}"
              headers_tjzxtc3 = {
                "Host":"uniapp.tjsztkj.com",
                "Connection":"keep-alive",
                "Session-Id":tjzxid,
                "content-type":"application/json",
                "source":"applet",
                "Accept-Encoding":"gzip,compress,br,deflate",
                "User-Agent":"Mozilla/5.0 (iPhone; CPU iPhone OS 17_6_1 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Mobile/15E148 MicroMessenger/8.0.49(0x18003137) NetType/WIFI Language/zh_CN",
                #"Referer":"https://servicewechat.com/wxba8ecb2410450cdd/5/page-frame.html",
              }
              #r3 = requests.post(url=url_tjzxtc3, headers=headers_tjzxtc3, json=data_tjzxtc3)
              try:
                  r3 = requests.get(url=url_tjzxtc3, headers=headers_tjzxtc3)
                  r3.raise_for_status()
              except:
                  print(f"\n请求异常：{chepai}  {ptmc}\n")
              else:
                r33 = r3.text
                zp = re.findall('(?<=enterFeatureUrl\":\").*?(?=\")',r33)
                if zp == []:
                    zp = "照片未知"
                else:
                    zp = zp[0]
                text = f"平台：{ptmc}\n车牌：{chepai}\n地址：{dz}\n地址：{dz1}\n入场：{sj}\n停留：{tl}\n照片：{zp}\n\n"
                
                print(text)
                
                检测结果 = 发送检测(text, f"{ptmc}  {chepai}  {sj}")
                if 检测结果:
                    print(检测结果)
                
    
        sj0 = (int(time.mktime(time.localtime(time.time()))))
        #sj13=random.randrange(100,333)
        #sj0 = f"{sj0}{sj13}"  #13位时间戳
######        天津城市港湾     ######
        ptmc = "126"
        a=random.randrange(3,5)
        time.sleep(a) #随机等待5-10秒一个
        url_csgwtc1 = f"https://tjctzg.com/parking/service/order/createUnclearedQrcode"
        headers_csgwtc1 = {
            "Host":"tjctzg.com",
            "Connection":"keep-alive",
            
            "content-type":"application/json",
            "Accept-Encoding":"gzip,compress,br,deflate",
            "User-Agent":"Mozilla/5.0 (iPhone; CPU iPhone OS 17_3 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Mobile/15E148 MicroMessenger/8.0.49(0x18003137) NetType/WIFI Language/zh_CN",
            "Referer":"https://servicewechat.com/wx3e5ab9662cf8d7ce/37/page-frame.html"
        }
        data_csgwtc1 = {
            "plate_no":chepai,
            "plate_no_color":"pnc_02",
            "_xcx_session_id":""
        }
        try:
            r1 = requests.post(url=url_csgwtc1, headers=headers_csgwtc1, json=data_csgwtc1)
            #r1 = requests.get(url=url_csgwtc1, headers=headers_csgwtc1)
            r1.raise_for_status()
        except:
            print(f"\n请求异常：{chepai}  {ptmc} \n")
        else:
          r11 = r1.text
          id = re.findall('(?<=qrcode_id\":\").*?(?=\")',r11)
          if id == []:
              print
          else:
            id = id[0]
            url_csgwtc2 = f"https://tjctzg.com/parking/service/logic/exec"
            headers_csgwtc2 = {
              "Host":"tjctzg.com",
              "Connection":"keep-alive",
              
              "content-type":"application/json",
              "Accept-Encoding":"gzip,compress,br,deflate",
              "User-Agent":"Mozilla/5.0 (iPhone; CPU iPhone OS 17_3 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Mobile/15E148 MicroMessenger/8.0.49(0x18003137) NetType/WIFI Language/zh_CN",
              "Referer":"https://servicewechat.com/wx3e5ab9662cf8d7ce/37/page-frame.html"
            }
            data_csgwtc2 = {
              "logic":"getOrdersByQRCode_V10",
              "param":{"qrcode_id":id,
              "scene":""},
              "_xcx_session_id":""
            }
            try:
                r2 = requests.post(url=url_csgwtc2, headers=headers_csgwtc2, json=data_csgwtc2)
                #r2 = requests.get(url=url_csgwtc2, headers=headers_csgwtc2)
                r2.raise_for_status()
            except:
                print(f"\n请求异常：{chepai}  {ptmc}\n")
            else:
              r22 = r2.text
              #print(r11,r22)
              dz = re.findall('(?<=parking_lot_name\":\").*?(?=\")',r22)
              if dz == []:
                  with open(rz100, "a", encoding="utf-8") as file:
                      file.write(f"{ptmc}-车牌：{chepai}=={r22}\n\n")
              else:
                dz = dz[0]
                sj = re.findall('(?<=parking_time\":\").*?(?=\")',r22)
                if sj == []:
                    sj = "时间未知"
                else:
                    sj = sj[0]
                tl = re.findall('(?<=stay_time\":\").*?(?=\")',r22)
                if tl == []:
                    print
                else:
                    tl = tl[0]
                text = f"平台：{ptmc}\n车牌：{chepai}\n地址：{dz}\n入场：{sj}\n\n"
                
                print(text)
                
                检测结果 = 发送检测(text, f"{ptmc}  {chepai}  {sj}")
                if 检测结果:
                    print(检测结果)
######       津南智慧路边      ######
        ptmc = "1207"
        dqsj = time.strftime('%Y-%m-%d+%H:%M:%S',time.localtime(time.time()))
        dqsj = f"{dqsj[0:11]}{urllib.parse.quote(dqsj[11:19])}"      
        phone = "1" + str(["3","5","7","8","9"][random.randrange(0,4)]) + str(random.randrange(123456789,987654321))
        url_津南智慧1 = f"http://tjxy.puzek.com/Account/GetOweFeeList"
        headers_津南智慧1 = {
            "Host":"tjxy.puzek.com",
            "Accept":"application/json, text/javascript, */*; q=0.01",
            "X-Requested-With":"XMLHttpRequest",
            "Accept-Language":"zh-CN,zh-Hans;q=0.9",
            "Accept-Encoding":"gzip, deflate",
            "Content-Type":"application/x-www-form-urlencoded; charset=UTF-8",
            "Origin":"http://tjxy.puzek.com",
            "User-Agent":uatou[random.randrange(0,585)].strip(),
            "Connection":"keep-alive",
            #"Referer":"http://tjxy.puzek.com/Account/OweList?plateNum=%E6%B4%A5ADB827&plateColor=%E8%93%9D",
            
           # "Cookie":"ASP.NET_SessionId=lvpmqx0gviu4ccdoaul0xfz1"
        }
        data_津南智慧1 = f"tele={phone}&platenum={chepai1}&startTime=2014-01-01+00%3A00%3A00&endTime={dqsj}&plateNumColor="
 
        try:
            r1 = requests.post(url=url_津南智慧1, headers=headers_津南智慧1, data=data_津南智慧1)
            #r1 = requests.get(url=url_津南智慧1, headers=headers_津南智慧1)
            r1.raise_for_status()
        except:
            print(f"\n请求异常：{chepai}  {ptmc}\n")
        else:
            r1 = r1.text
            #print(r1)
            sj = re.findall('(?<=StartTime\":\").*?(?=\")',r1)
            if sj == []:
                with open(rz100, "a", encoding="utf-8") as file:
                    file.write(f"{ptmc}-车牌：{chepai}=={r1}\n\n")
            else:
                dz = re.findall('(?<=StreetName\":\").*?(?=\")',r1)
                dz1 = re.findall('(?<=DistrictName\":\").*?(?=\")',r1)
                dz2 = re.findall('(?<=StationName\":\").*?(?=\")',r1)
                lk = re.findall('(?<=CloseTime\":\").*?(?=\")',r1)
                parkcode = re.findall('(?<=ParkCode\":\").*?(?=\")',r1)
                
                全部= ''
                if len(sj) >= 2:
                    if len(sj) == len(lk):
                        for i in range(len(sj)):
                            全部 = f'{全部}入场：{sj[i]}\n离开：{lk[i]}\n地址：天津市{dz[i]}-{dz1[i]}-{dz2[i]}\n'
                    else:
                        for i in range(len(sj) - 1):
                            全部 = f'{全部}入场：{sj[i]}\n离开：{lk[i]}\n地址：天津市{dz[i]}-{dz1[i]}-{dz2[i]}\n'
                地址 = dz[0] if dz != [] else "未知"
                离开 = lk[0] if lk != [] else "未知"
                时间 = sj[0] if sj != [] else "未知"
                地址 = dz[0] if dz != [] else "未知"
                地址1 = dz1[0] if dz1 != [] else "未知"
                地址2 = dz2[0] if dz2 != [] else "未知"
                parkcode = parkcode[0] if parkcode != [] else "未知"
                startTime = 时间.replace(':', '%3A').replace('T', '+')
                endTime = 离开.replace(':', '%3A').replace('T', '+')
                url = f'http://tjxy.puzek.com/Account/GetOweFeePicList'
                headers = {
                    'Host': 'tjxy.puzek.com',
                    'Accept': 'application/json, text/javascript, */*; q=0.01',
                    'X-Requested-With': 'XMLHttpRequest',
                    'Accept-Language': 'zh-CN,zh-Hans;q=0.9',
                    'Accept-Encoding': 'gzip, deflate',
                    'Content-Type': 'application/x-www-form-urlencoded; charset=UTF-8',
                    'Origin': 'http://tjxy.puzek.com',
                    'User-Agent': uatou[random.randrange(0,585)].strip(),
                    'Connection': 'keep-alive',
                    #'Referer': 'http://tjxy.puzek.com/Account/OweList?plateNum=%E4%BA%ACQL8653&platenumcolor=%E8%93%9D&unionid=',
                    #'Content-Length': '82',
                    #'Cookie': 'ASP.NET_SessionId=s3dtzzir1qlqwasv0ox0udim',
                }
                data = f'parkcode={parkcode}&startTime={startTime}&endTime={endTime}'
                try:
                    data = requests.post(url=url, headers=headers, data=data)
                    data.raise_for_status()
                except:
                    print(f"\n请求异常：津南")#{chepai}  {ptmc}\n")
                else:
                    data = data.text
                    照片 = ""
                    parkcode = re.findall('(?<=Location\":\").*?(?=\")',data)
                    for i in range(len(parkcode)):
                        照片 = f"{照片}{parkcode[i]}\n\n"
                text = f"平台：{ptmc}-路边记录\n车牌：{chepai}\n地址：天津市{地址}-{地址1}\n地址：天津市{地址2}\n入场：{时间}\n离开：{离开}\n照片：{照片}全部记录：\n{全部}\n\n"#""
                print(text)
                检测结果 = 发送检测(text, f"{ptmc}  {chepai}  {时间}")
                if 检测结果:
                    print(检测结果)
        
######       津辰路边停车      ######
        ptmc = "1208"
        url_津辰停车2 = f"https://road.tjjctcgl.com/mp/order/list_unpay"
        headers_津辰停车2 = {
            "Host":"road.tjjctcgl.com",
            "Connection":"keep-alive",
            
            "Access-Token":"9f5084e69fe7475ba2a0aa433a0a67ac",
            "content-type":"application/json;charset=UTF-8",
            "Login-Way":"MicroMessenger",
            "AccessToken":"9f5084e69fe7475ba2a0aa433a0a67ac",
            "Accept-Encoding":"gzip,compress,br,deflate",
            "User-Agent":uatou[random.randrange(0,585)].strip(),
            "Referer":"https://servicewechat.com/wx4280cf962f76c3a1/19/page-frame.html"
        }
        data_津辰停车2 = {
            "pageNo":1,
            "pageSize":20,
            "plateNum":chepai,
            "tradeNo":""
        }
        try:
            r2 = requests.post(url=url_津辰停车2, headers=headers_津辰停车2, json=data_津辰停车2)
            #r2 = requests.get(url=url_津辰停车2, headers=headers_津辰停车2)
            r2.raise_for_status()
        except:
            print(f"\n请求异常：{chepai}  {ptmc}\n")
        else:
            r2 = r2.text
            dz = re.findall('(?<=parkName\":\").*?(?=\")',r2)
            sj = re.findall('(?<=enterTime\":).*?(?=,)',r2)
            lk = re.findall('(?<=exitTime\":).*?(?=,)',r2)
            tl = re.findall('(?<=parkTime\":\").*?(?=\")',r2)
            bz = re.findall('(?<=orderNum\":\").*?(?=\")',r2)
            if dz == []:
                with open(rz100, "a", encoding="utf-8") as file:
                    file.write(f"{ptmc}-车牌：{chepai}=={r1}\n\n")
            else:
                url_津辰停车33 = f"https://road.tjjctcgl.com/mp/order/detail/{bz[0]}"
                try:
                    #r2 = requests.post(url=url_津辰停车2, headers=headers_津辰停车2, json=data_津辰停车2)
                    r33 = requests.get(url=url_津辰停车33, headers=headers_津辰停车2)
                    r33.raise_for_status()
                except:
                    print(f"\n请求异常：{chepai}  {ptmc}\n")
                else:
                    r33 = r33.text
                    bz = re.findall('(?<=enterImgUrls\":\[\").*?(?=\")',r33)
                    bz = bz[0] if bz != [] else "未知"
                全部 = ""
                if len(dz) >= 2:
                    if len(dz) == len(sj) == len(lk) == len(tl): 
                        for i in range(len(dz)):
                            地址 = dz[i] if dz != [] else "未知"
                            时间 = datetime.datetime.fromtimestamp(int(sj[i][0:10])) if sj != [] else "未知"
                            离开 = datetime.datetime.fromtimestamp(int(lk[i][0:10])) if lk != [] else "未知"
                            停留 = tl[i] if tl != [] else "未知"
                            全部 = f"{全部}地址：{地址}\n入场：{时间}\n离开：{离开}\n停留：{停留}\n"
                dz = dz[0] if dz != [] else "未知"
                sj = datetime.datetime.fromtimestamp(int(sj[0][0:10])) if sj != [] else "未知"
                lk = datetime.datetime.fromtimestamp(int(lk[0][0:10])) if lk != [] else "未知"
                tl = tl[0] if tl != [] else "未知"
                text = f"平台：{ptmc}\n车牌：{chepai}\n地址：天津市{dz}\n入场：{sj}\n停留：{tl}\n离开：{lk}\n备注：{bz}\n\n全部记录：\n{全部}\n\n"
                print(text)
                检测结果 = 发送检测(text, f"{ptmc}  {chepai}  {sj}")
                if 检测结果:
                    print(检测结果)
######       天津e泊客历史      ######
        ptmc = "天津e泊客历史"
        vehicle = chepai
        plate_color = "绿" if len(vehicle) == 8 else "蓝"
        url = f'https://user-parking.zrzkwlw.com/api/api-pmsorder/v1/order/order/history-order?plateColor={urllib.parse.quote(plate_color)}&plateNum={urllib.parse.quote(vehicle)}'
        headers = {
            'Host': 'user-parking.zrzkwlw.com',
            'Connection': 'keep-alive',
            'content-type': 'application/json;charset=UTF-8',
            'Accept-Encoding': 'gzip,compress,br,deflate',
            'User-Agent': uatou[random.randrange(0,585)].strip(),
            'Referer': 'https://servicewechat.com/wxe1e8db9f98e8911a/52/page-frame.html',
        }
        
        try:
            data = requests.get(url=url, headers=headers)
            data.raise_for_status()
        except:
            print(f"\n请求异常：天津e泊客历史")#{chepai}  {ptmc}\n")
        else:
            data = data.text
            #print(f"天津e泊客历史\n{vehicle}{data}")
            if "parkingLotAddr" not in data:
                with open(rz100, "a", encoding="utf-8") as file:
                    file.write(f"{ptmc}-车牌：{chepai}=={data}\n\n")
            else:
                inTime = re.findall(r'"entryTime"\s*:\s*"([^"]+)"', data)
                parkName = re.findall(r'"parkingLotAddr"\s*:\s*"([^"]+)"', data)
                stopTime = re.findall(r'"exitTime"\s*:\s*"([^"]+)"', data)
                beizhu = re.findall(r'"https:\s*([^"]+)', data)
                zhengti = ""
                zuixiao = sorted([len(stopTime),len(inTime),len(parkName)])
                for i in range(zuixiao[0]):
                    zhengti = f'{zhengti}\n地址：{parkName[i]}\n入场：{inTime[i]}\n停留：{stopTime[i]}'
                for i in range(len(beizhu)):
                    zhengti = f'{zhengti}\n链接: https:{beizhu[i]}\n'
                
                inTime = inTime[0] if inTime else "未知时间"
                parkName = parkName[0] if parkName else "未知车场"
                stopTime = stopTime[0] if stopTime else "未知停留"
                beizhu = beizhu[0] if beizhu else "未知备注"
                
                text = f"平台：{ptmc}\n车牌：{chepai}\n地址：{parkName}\n入场：{inTime}\n停留：{stopTime}\n备注：https:{beizhu}\n全部记录：\n{zhengti}\n"
                print(text)
                检测结果 = 发送检测(text, f"{ptmc}  {chepai}  {inTime}")
                if 检测结果:
                    print(检测结果)
        
######       天津e泊客当前      ######
        ptmc = "天津e泊客当前"
        vehicle = chepai
        plate_color = "绿" if len(vehicle) == 8 else "蓝"
        url = f'https://user-parking.zrzkwlw.com/api/api-pmsorder/v1/order/order/order-detail-lock?plateColor={urllib.parse.quote(plate_color)}&plateNum={urllib.parse.quote(vehicle)}'
        headers = {
            'Host': 'user-parking.zrzkwlw.com',
            'Connection': 'keep-alive',
            'content-type': 'application/json;charset=UTF-8',
            'Accept-Encoding': 'gzip,compress,br,deflate',
            'User-Agent': uatou[random.randrange(0,585)].strip(),
            'Referer': 'https://servicewechat.com/wxe1e8db9f98e8911a/52/page-frame.html',
        }
        
        try:
            data = requests.get(url=url, headers=headers)
            data.raise_for_status()
        except:
            print(f"\n请求异常：天津e泊客当前")#{chepai}  {ptmc}\n")
        else:
            data = data.text
            #print(f"天津e泊客当前\n{vehicle}{data}")
            if "parkingLotAddr" not in data:
                with open(rz100, "a", encoding="utf-8") as file:
                    file.write(f"{ptmc}-车牌：{chepai}=={data}\n\n")
            else:
                inTime = re.findall(r'"entryTime"\s*:\s*"([^"]+)"', data)
                parkName = re.findall(r'"parkingLotAddr"\s*:\s*"([^"]+)"', data)
                stopTime = re.findall(r'"spanDurationStr"\s*:\s*"([^"]+)"', data)
                beizhu = re.findall(r'"parkingLotName"\s*:\s*"([^"]+)"', data)
                beizhu1 = re.findall(r'"parkingLotId"\s*:\s*"([^"]+)"', data)
                zhengti = ""
                if beizhu1 != []:
                    url = f'https://user-parking.zrzkwlw.com/api/api-pmsbasic/v1/parkinglot/{beizhu1[0]}'
                    headers = {
                        'Host': 'user-parking.zrzkwlw.com',
                        'Connection': 'keep-alive',
                        'content-type': 'application/json;charset=UTF-8',
                        'Accept-Encoding': 'gzip,compress,br,deflate',
                        'User-Agent': uatou[random.randrange(0,585)].strip(),
                        'Referer': 'https://servicewechat.com/wxe1e8db9f98e8911a/52/page-frame.html',
                    }
                    
                    try:
                        data = requests.get(url=url, headers=headers)
                        data.raise_for_status()
                    except:
                        print(f"\n请求异常：天津e泊客当前2")#{chepai}  {ptmc}\n")
                    else:
                        data = data.text
                        #print(f"天津e泊客当前2\n{vehicle}{data}")
                        经度 = re.findall(r'"centralLng"\s*:\s*"([^"]+)"', data)
                        纬度 = re.findall(r'"centralLat"\s*:\s*"([^"]+)"', data)
                        链接 = re.findall(r'"url"\s*:\s*"([^"]+)"', data)
                        if 经度 != [] and 纬度 != [] and 链接 != []:
                            zhengti = f'链接：{链接[0]}\n经纬：https://uri.amap.com/marker?markers={经度[0]},{纬度[0]}&src=uriapi&innersrc=uriapi'
                        
                inTime = inTime[0] if inTime else "未知时间"
                parkName = parkName[0] if parkName else "未知车场"
                stopTime = stopTime[0] if stopTime else "未知停留"
                beizhu = beizhu[0] if beizhu else "未知备注"
                
                text = f"平台：{ptmc}\n车牌：{chepai}\n地址：{parkName}\n入场：{inTime}\n停留：{stopTime}\n备注：{beizhu}\n全部记录：\n{zhengti}\n"
                print(text)
                检测结果 = 发送检测(text, f"{ptmc}  {chepai}  {inTime}")
                if 检测结果:
                    print(检测结果)
    print(f"第12 天津1-10-第{xhcs}遍运行结束,等待{xhjg}秒继续")
    time.sleep(xhjg)
  print(f"第12 天津10个结束")

def xc13():
  
  xhcs = 0   #循环次数
  xhjg = xhjg1 * 60#设置分钟数
  for i in range(xhzs):  #循环次数设置
    xhcs = xhcs + 1
    for chepai in 列表车牌:
        chepai1 = urllib.parse.quote(chepai)
        #a=random.randrange(1,3)
        #time.sleep(a)#强制等待
        with open(TZrz0, "r", encoding="utf-8") as tzrz:
            tzrz = tzrz.readlines()[-1].strip()
            if tzrz == "停止":
                sys.exit()#停止运行
            while tzrz == "暂停":
                time.sleep(60)
                with open(TZrz0, "r", encoding="utf-8") as tzrz:
                    tzrz = tzrz.readlines()[-1].strip()
        sj = (int(time.mktime(time.localtime(time.time()))))
        sj13=random.randrange(100,333)
        sj0 = f"{sj}{sj13}"  #13位时间戳
######      美天停车       ######
        ptmc = "131"
        url_mttc1 = f"https://api.meitianiot.com/api/wx/v1/plateNoPayment/parkOrderSummary/getByPlateNoV3?parkNo=&plateNo={chepai1}"
        headers_mttc1 = {
            "Host":"api.meitianiot.com",
            "Connection":"keep-alive",
            "TRACE_ID":"scICXV75",
            "TRACEID":"scICXV75",
            "content-type":"application/json",
            "TIMESTAMP":sj0,
            "Accept-Encoding":"gzip,compress,br,deflate",
            "User-Agent":"Mozilla/5.0 (iPhone; CPU iPhone OS 17_3 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Mobile/15E148 MicroMessenger/8.0.49(0x18003137) NetType/WIFI Language/zh_CN"
        }
        #r1 = requests.post(url=url_mttc1, headers=headers_mttc1, json=data_mttc1)
        try:
            r1 = requests.get(url=url_mttc1, headers=headers_mttc1)
            r1.raise_for_status()
        except:
            print(f"\n请求异常：{chepai}  {ptmc} \n")
        else:
          r11 = r1.text
          dz = re.findall('(?<=parkName\":\").*?(?=\")',r11)
          if dz == []:
            with open(rz100, "a", encoding="utf-8") as file:
                file.write(f"{ptmc}-车牌：{chepai}=={r11}\n\n")
          else:
            dz = dz[0]
            dz1 = re.findall('(?<=name\":\").*?(?=\")',r11)
            if dz1 == []:
                print
            else:
                dz1 = dz1[0]
            sj = re.findall('(?<=startDate\":).*?(?=\,)',r11)
            if sj == []:
                sj = "时间未知"
            else:
              sj = sj[-1]
              if sj == "null":
                sj = "时间未知"
              else:
                #输出年月日时分秒时间
                sj = sj[0:10]#取 时间戳前10位
                sj = int(sj)#字符串 转换数字 
                sj = datetime.datetime.fromtimestamp(sj)
            text = f"平台：{ptmc}\n车牌：{chepai}\n地址：{dz}\n地址：{dz1}\n入场：{sj}\n\n"
            print(text)
            检测结果 = 发送检测(text, f"{ptmc}  {chepai}  {sj}")
            if 检测结果:
                print(检测结果)
            
        """
        sj10 = (int(time.mktime(time.localtime(time.time()))))#时间戳
        sj13=random.randrange(100,333)#随礼3位数
        sj13 = f"{sj10}{sj13}"  #13位时间戳组合
        
######      云南昆明宜良智慧       ######
        ptmc = "132"
        cpsl = len(chepai)#车牌数量长度
        if cpsl == 7:
            cpys = 10#蓝牌
        if cpsl == 8:
            cpys = 11#绿牌
        url_kmyiliang1 = f"https://hhsp.ynyltc.cn/miniapp/parking-order/payfor/page?license={chepai1}&vehicleType={cpys}&pageNumber=1&pageSize=10"
        headers_kmyiliang1 = {
            "Host":"hhsp.ynyltc.cn",
            "Connection":"keep-alive",
            "content-type":"application/json",
            "System-Code":"YLZHTC-MINI-APP",
            "Accept-Encoding":"gzip,compress,br,deflate",
            "User-Agent":"Mozilla/5.0 (iPhone; CPU iPhone OS 18_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Mobile/15E148 MicroMessenger/8.0.49(0x18003112) NetType/WIFI Language/zh_CN",
            #"Referer":"https://servicewechat.com/wxe23638271cd70163/8/page-frame.html"
        }
        #r1 = requests.post(url=url_kmyiliang1, headers=headers_kmyiliang1, json=data_kmyiliang1)
        try:
            r1 = requests.get(url=url_kmyiliang1, headers=headers_kmyiliang1)
            r1.raise_for_status()
        except:
            print(f"\n请求异常：{chepai}  {ptmc} \n")
        else:
          r11 = r1.text
          #print(r11)
          dz = re.findall('(?<=parkingName\":\").*?(?=\")',r11)
          if dz == []:
            with open(rz100, "a", encoding="utf-8") as file:
                file.write(f"{ptmc}-车牌：{chepai}=={r11}\n\n")
          else:
            dz = dz[0]
            sj = re.findall('(?<=startTime\":\").*?(?=\")',r11)
            if sj == []:
                sj = "时间未知"
            else:
                sj = sj[0]
            tl = re.findall('(?<=endTime\":\").*?(?=\")',r11)
            if tl == []:
                tl = "时间未知"
            else:
                tl = tl[0]
            je = re.findall('(?<=arrearage\":).*?(?=\,)',r11)
            if je == []:
                je = "未知金额"
            else:
                je = je[0]
                je = int(je) / 100
            text = f"平台：{ptmc}\n车牌：{chepai}\n地址：{dz}\n入场：{sj}\n停留：{tl}\n金额：{je}\n\n"
            print(text)
            检测结果 = 发送检测(text, f"{ptmc}  {chepai}  {sj}")
            if 检测结果:
                print(检测结果)
            
        """
        sj10 = (int(time.mktime(time.localtime(time.time()))))#时间戳
        sj13=random.randrange(100,333)#随礼3位数
        sj13 = f"{sj10}{sj13}"  #13位时间戳组合
######       重庆江北区城市      ######
        ptmc = "133"
        url_cqjbqcs1 = f"https://jbtc.boluokj.com/onet-app/prepayment/quickPayment/get/orders"
        headers_cqjbqcs1 = {
            "Host":"jbtc.boluokj.com",
            "Connection":"keep-alive",
            
            "content-type":"application/json",
            "tenantId":"2",
            "authKey":"",
            "apptype":"2",
            "Accept-Encoding":"gzip,compress,br,deflate",
            "User-Agent":"Mozilla/5.0 (iPhone; CPU iPhone OS 18_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Mobile/15E148 MicroMessenger/8.0.49(0x18003112) NetType/WIFI Language/zh_CN",
            #"Referer":"https://servicewechat.com/wx943f9721557462d8/8/page-frame.html"
        }
        data_cqjbqcs1 = {
            "current":1,
            "size":10,
            "parameter":{
                "plateColor":1,
                "plateNo":chepai
            }
        }
        try:
            r1 = requests.post(url=url_cqjbqcs1, headers=headers_cqjbqcs1, json=data_cqjbqcs1)
            #r1 = requests.get(url=url_cqjbqcs1, headers=headers_cqjbqcs1)
            r1.raise_for_status()
        except:
            print(f"\n请求异常：{chepai}  {ptmc} \n")
        else:
          r11 = r1.text
          #print(r11)
          dz = re.findall('(?<=ccmc\":\").*?(?=\")',r11)
          if dz == []:
            with open(rz100, "a", encoding="utf-8") as file:
                file.write(f"{ptmc}-车牌：{chepai}=={r11}\n\n")
          else:
            dz = dz[0]
            sj = re.findall('(?<=rwsj\":).*?(?=\,)',r11)
            if sj == []:
                sj = "时间未知"
            else:
                sj = sj[0]#获取时间戳  转换日期
                sj = sj[0:10]#十位时间戳
                sj = int(sj)#转化数字
                sj = datetime.datetime.fromtimestamp(sj)#转换日期   
            tl = re.findall('(?<=chargeTime\":).*?(?=\,)',r11)
            if tl == []:
                tl = "时间未知"
            else:
                # 秒数  转换?天?小时?分钟?秒
                tl = tl[0]
                tl = int(tl)#字符串 转换数字 
                # 秒数  转换?天?小时?分钟?秒
                m, s = divmod(tl, 60)#变量秒数,秒数
                h, m = divmod(m, 60)#转换分钟数
                d, h = divmod(h, 24)#转换天数+小时
                tl = f"{d}天{h}时{m}分{s}秒"
            je = re.findall('(?<=cjsj\":).*?(?=\,)',r11)
            if je == []:
                je = "未知金额"
            else:
                je = je[0]#获取时间戳  转换日期
                je = je[0:10]#十位时间戳
                je = int(je)#转化数字
                je = datetime.datetime.fromtimestamp(je)#转换日期
            text = f"平台：{ptmc}\n车牌：{chepai}\n地址：{dz}\n入场：{sj}\n停留：{tl}\n离开：{je}\n\n"
            print(text)
            检测结果 = 发送检测(text, f"{ptmc}  {chepai}  {sj}")
            if 检测结果:
                print(检测结果)
######       新疆新云E停      ######
        ptmc = "1304"
        url_新疆新云E停 = f"https://city-xinyun.keytop.cn/city-consumer/consumer/plateForm/carUnpaidOrder"
        headers_新疆新云E停 = {
            "Host":"city-xinyun.keytop.cn",
            "Connection":"keep-alive",
            "Content-Type":"application/json;charset=UTF-8",
            "Accept":"application/json, text/plain, */*",
            "Sec-Fetch-Site":"same-origin",
            "Accept-Language":"zh-CN,zh-Hans;q=0.9",
            "sourceChannel":"1",
           # "token":"88_HvvlIMS-HsgNUBS9IyiQiDHM1Y-KLGUVuU_Kks7kaDLg7cySWn8I2vHXCYuGOyZZoZsb9_bYRXPRWS0_Brai__VApI7OIYodWrLHnCYZHbA",
            "Sec-Fetch-Mode":"cors",
            "Origin":"https://city-xinyun.keytop.cn",
            "applicationId":"3",
            "User-Agent":uatou[random.randrange(0,585)].strip(),
            #"Referer":"https://city-xinyun.keytop.cn/OrderListbySearch?code=041DJOkl2DF4Re4SsIll2A4RKf2DJOkB&state=ogavg32mg8kjspeocy6ufe&carNo=%E4%BA%ACA99999",
            
            "Accept-Encoding":"gzip, deflate, br",
            "Sec-Fetch-Dest":"empty",
            "Cookie":"Login-Status=2"
        }
        data_新疆新云E停 = {
            "carNo":chepai,
            "bindFlag":False,
            "queryTypeFlag":True
        }
        try:
            r = requests.post(url=url_新疆新云E停, headers=headers_新疆新云E停, json=data_新疆新云E停)
            #r = requests.get(url=url_新疆新云E停, headers=headers_新疆新云E停)
            r.raise_for_status()
        except:
            print(f"\n请求异常：新疆新云E停")#{chepai}  {ptmc}\n")
        else:
            r = r.text
            #print(f"新疆新云E停\n{r}")
            with open(rz100, "a", encoding="utf-8") as file:
                file.write(f"{ptmc}-车牌：{chepai}=={r}\n\n")
            dz = re.findall('(?<=parkName\":\").*?(?=\")',r)
            if dz != []:
                sj = re.findall('(?<=inTime\":\").*?(?=\")',r)
                地址 = dz[0] if dz != [] else "未知"
                时间 = sj[0] if sj != [] else "未知"
                text = f"平台：{ptmc}\n车牌：{chepai}\n地址：{地址}\n入场：{时间}\n\n"
                print(text)
                检测结果 = 发送检测(text, f"{ptmc}  {chepai}  {时间}")
                if 检测结果:
                    print(检测结果)
        """
######     成都智慧        ######
        ptmc = "1305"
        cpsl = len(chepai)#车牌数量长度
        if cpsl == 7:
            cpys = f"蓝|{chepai}"#蓝牌
        if cpsl == 8:
            cpys = f"绿|{chepai}"#绿牌
        chepai1 = urllib.parse.quote(cpys)
        url_成都智慧静态 = f"https://app.usercenter.sparkingcd.com:8982/pay/1/getParkingFeeByPlateNumberAndUserNo?plateNumber={chepai1}"
        headers_成都智慧静态 = {
            "Host":"app.usercenter.sparkingcd.com:8982",
            "Connection":"keep-alive",
            "userId":"",
            "content-type":"application/x-www-form-urlencoded",
            "sign":"C3DD00FF48F3D3FECC6CCA06D9D11B8D",
            "ts":"1736533802118",
            "acvalidate":"",
            "clientType":"9",
            "token":"",
            "virtualUserId":"Q5mHnkEJLx5Ay8CF20Q10Fzgutb3OfF7514CpOrD+Lo=",
            "regFrom":"APPLET",
            "serviceTenantId":"100000",
            "Accept-Encoding":"gzip,compress,br,deflate",
            "User-Agent":uatou[random.randrange(0,585)].strip(),
            "Referer":"https://servicewechat.com/wx4a6bf28b82a22d3a/211/page-frame.html"
        }
        try:
            #r = requests.post(url=url_成都智慧静态, headers=headers_成都智慧静态, json=data_成都智慧静态)
            r = requests.get(url=url_成都智慧静态, headers=headers_成都智慧静态)
            r.raise_for_status()
        except:
            print(f"\n请求异常：成都智慧静态")#{chepai}  {ptmc}\n")
        else:
            r = r.text
            #print(f"成都智慧静态\n{r}")
            with open(rz100, "a", encoding="utf-8") as file:
                file.write(f"{ptmc}-车牌：{chepai}=={r}\n\n")
            dz = re.findall('(?<=parklotAddress\":\").*?(?=\")',r)
            if dz != []:
                sj = re.findall('(?<=parkTime\":\").*?(?=\")',r)
                lk = re.findall('(?<=leavTime\":\").*?(?=\")',r)
                tl = re.findall('(?<=parkingTime\":\").*?(?=\")',r)
                jd = re.findall('(?<=longitude\":\").*?(?=\")',r)
                wd = re.findall('(?<=latitude\":\").*?(?=\")',r)
                全部= ''
                if len(dz) >= 2:
                    if len(dz) == len(sj) == len(lk) == len(tl):
                        for i in range(len(dz)):
                            全部 = f'{全部}地址：{dz[i]}\n入场：{sj[i]}\n离开：{lk[i]}\n停留：{tl[i + 1]}\n'
                    else:
                        for i in range(len(dz) - 1):
                            全部 = f'{全部}地址：{dz[i]}\n入场：{sj[i]}\n离开：{lk[i]}\n停留：{tl[i + 1]}\n'
                地址 = dz[0] if dz != [] else "未知"
                时间 = sj[0] if sj != [] else "未知"
                离开 = lk[0] if lk != [] else "未知"
                停留 = tl[1] if tl != [] else "未知"
                经度 = jd[0] if jd != [] else "未知"
                纬度 = wd[0] if wd != [] else "未知"
                text = f"平台：{ptmc}\n车牌：{chepai}\n地址：{地址}\n入场：{时间}\n离开：{离开}\n停留：{停留}\n经纬：{经度},{纬度}\n\n全部记录：\n{全部}\n"
                print(text)
                检测结果 = 发送检测(text, f"{ptmc}  {chepai}  {时间}")
                if 检测结果:
                    print(检测结果)
        
######      云南昆明云智停车       ######
        ptmc = "1306"
        url_云南昆明云智停车 = f"https://mobile.yzparking.cn/trade/feeTrade/userSearchFeeTrade"
        headers_云南昆明云智停车 = {
            "Host":"mobile.yzparking.cn",
            "Connection":"keep-alive",
            
            "APP-FROM":"yunZhi",
            "APP-ID":"wx629863dda52fb520",
            "content-type":"application/json",
            "Authorization":云南昆明云智验证码,
            "Accept-Encoding":"gzip,compress,br,deflate",
            "User-Agent":uatou[random.randrange(0,585)].strip(),
            "Referer":"https://servicewechat.com/wx629863dda52fb520/278/page-frame.html"
        }
        data_云南昆明云智停车 = {
            "parkId":"",
            "type":"CARPLATE",
            "idNo":chepai,
            "isAlliance":1,
            "allOwner":1
        }
        try:
            r = requests.post(url=url_云南昆明云智停车, headers=headers_云南昆明云智停车, json=data_云南昆明云智停车)
            #r = requests.get(url=url_云南昆明云智停车, headers=headers_云南昆明云智停车)
            r.raise_for_status()
        except:
            print(f"\n请求异常：云南昆明云智停车")#{chepai}  {ptmc}\n")
        else:
            r = r.text
            #print(f"云南昆明云智停车\n{r}")
            with open(rz100, "a", encoding="utf-8") as file:
                file.write(f"{ptmc}-车牌：{chepai}=={r}\n\n")
            dz = re.findall('(?<=address\":\").*?(?=\")',r)
            if dz != []:
                dz1 = re.findall('(?<=district\":\").*?(?=\")',r)
                dz2 = re.findall('(?<=city\":\").*?(?=\")',r)
                sj = re.findall('(?<=startPayTime\":\").*?(?=\")',r)
                lk = re.findall('(?<=outPassTime\":\").*?(?=\")',r)
                tl = re.findall('(?<=parkTime\":).*?(?=,)',r)
                zp = re.findall('(?<=parkImg\":\").*?(?=\")',r)
                全部= ''
                if len(dz) >= 2:
                    if len(dz) == len(dz2) == len(dz1) == len(sj) == len(lk) == len(tl):
                        for i in range(len(dz)):
                            全部 = f'{全部}地址：{dz2[i]}-{dz1[i]}\n地址：{dz[i]}\n入场：{sj[i]}\n离开：{lk[i]}\n停留：{tl[i]}\n'
                    else:
                        for i in range(len(dz) - 1):
                            全部 = f'{全部}地址：{dz2[i]}-{dz1[i]}\n地址：{dz[i]}\n入场：{sj[i]}\n离开：{lk[i]}\n停留：{tl[i]}\n'
                地址 = dz[0] if dz != [] else "未知"
                地址1 = dz1[0] if dz1 != [] else "未知"
                地址2 = dz2[0] if dz2 != [] else "未知"
                时间 = sj[0] if sj != [] else "未知"
                离开 = lk[0] if lk != [] else "未知"
                停留 = tl[0] if tl != [] else "未知"
                照片 = zp[0] if zp != [] else "未知"
                text = f"平台：{ptmc}\n车牌：{chepai}\n地址：{地址2}-{地址1}\n地址：{地址}\n入场：{时间}\n离开：{离开}\n停留：{停留}\n照片：{照片}\n\n全部记录：\n{全部}\n"
                print(text)
                检测结果 = 发送检测(text, f"{ptmc}  {chepai}  {时间}")
                if 检测结果:
                    print(检测结果)
        """
    print(f"第13 云贵川渝1-6-第{xhcs}遍运行结束,等待{xhjg}秒继续")
    time.sleep(xhjg)
  print(f"第13 云贵川渝新6结束")

def xc14():
  huzhuyzm = "cfe6b251-50a6-41c3-976c-8cd206812d2c"
######    广东互助         ######
  
  xhcs = 0   #循环次数
  xhjg = xhjg1 * 60#设置分钟数
  for i in range(xhzs):  #循环次数设置
    xhcs = xhcs + 1
    for chepai in 列表车牌:
        chepai1 = urllib.parse.quote(chepai)
        #a=random.randrange(1,3)
        #time.sleep(a)#强制等待
        with open(TZrz0, "r", encoding="utf-8") as tzrz:
            tzrz = tzrz.readlines()[-1].strip()
            if tzrz == "停止":
                sys.exit()#停止运行
            while tzrz == "暂停":
                time.sleep(60)
                with open(TZrz0, "r", encoding="utf-8") as tzrz:
                    tzrz = tzrz.readlines()[-1].strip()
        sj = (int(time.mktime(time.localtime(time.time()))))
        sj13=random.randrange(100,333)
        sj = f"{sj}{sj13}"  #13位时间戳
######      广州泊车       ######
        ptmc = "1401"
        url_guangzhoubc1 = f"https://applet.gz.aipark.com/applet/2.0//order/getCarDebtList"
        headers_guangzhoubc1 = {
            "Host":"applet.gz.aipark.com",
            "Connection":"keep-alive",
            
            "Session-Id":"",
            "content-type":"application/x-www-form-urlencoded",
            "Accept-Encoding":"gzip,compress,br,deflate",
            "User-Agent":"Mozilla/5.0 (iPhone; CPU iPhone OS 17_3 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Mobile/15E148 MicroMessenger/8.0.49(0x18003137) NetType/WIFI Language/zh_CN"
            #"Referer":"https://servicewechat.com/wx5a9860dfb101b580/58/page-frame.html"
        }
        data_guangzhoubc1 = f"pageSize=10&pageNum=1&plateNumber={chepai1}&exitDate=&plateColor=0&type=&parkId=&carType="
        try:
            r1 = requests.post(url=url_guangzhoubc1, headers=headers_guangzhoubc1, data=data_guangzhoubc1)
            #r1 = requests.get(url=url_guangzhoubc1, headers=headers_guangzhoubc1)
            r1.raise_for_status()
        except:
            print(f"\n请求异常：{chepai}  {ptmc} \n")
        else:
          r11 = r1.text
          dz = (re.findall(r"(?<=parkRecordId\":\").*?(?=\")", r11))
          if dz == []:
              with open(rz100, "a", encoding="utf-8") as file:
                  file.write(f"{ptmc}-车牌：{chepai}=={r11}\n\n")
          else:
            dz = dz[0]
            url_guangzhoubc2 = f"https://applet.gz.aipark.com/applet/2.0/parkrecord/getRecord/{dz}"
            headers_guangzhoubc2 = {
              "Host":"applet.gz.aipark.com",
              "Connection":"keep-alive",
              #"Session-Id":"4ea983aac0c806e1870268d4cba3b92b",
              "content-type":"application/x-www-form-urlencoded",
              "Accept-Encoding":"gzip,compress,br,deflate",
              "User-Agent":"Mozilla/5.0 (iPhone; CPU iPhone OS 17_3 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Mobile/15E148 MicroMessenger/8.0.49(0x18003137) NetType/WIFI Language/zh_CN"
              #"Referer":"https://servicewechat.com/wx5a9860dfb101b580/58/page-frame.html",
            }
            #r2 = requests.post(url=url_guangzhoubc2, headers=headers_guangzhoubc2, json=data_guangzhoubc2)
            try:
                r2 = requests.get(url=url_guangzhoubc2, headers=headers_guangzhoubc2)
                r2.raise_for_status()
            except:
                print(f"\n请求异常：{chepai}  {ptmc}\n")
            else:
              r22 = r2.text
              dz = re.findall('(?<=parkName\":\").*?(?=\")',r22)
              dz1 = re.findall('(?<=areaName\":\").*?(?=\")',r22)
              dz2 = re.findall('(?<=parkAddress\":\").*?(?=\")',r22)
              sj = re.findall('(?<=entryTimeStr\":\").*?(?=\")',r22)
              tl = re.findall('(?<=exitTimeStr\":\").*?(?=\")',r22)
              if sj == []:
                  sj ="时间未知"
              else:
                  sj = sj[0]
              if tl == []:
                  print
              else:
                  tl = tl[0]
              if dz == []:
                  print
              else:
                  dz = dz[0]
              if dz1 == []:
                  print
              else:
                  dz1 = dz1[0]
              if dz2 == []:
                  print
              else:
                  dz2 = dz2[0]
              text = f"平台：{ptmc}\n车牌：{chepai}\n地址：{dz}===>{dz1}\n地址：{dz2}\n入场：{sj}\n停留：{tl}\n"
              print(text)
              检测结果 = 发送检测(text, f"{ptmc}  {chepai}  {sj}")
              if 检测结果:
                  print(检测结果)
              
        """
        sj = (int(time.mktime(time.localtime(time.time()))))
        sj13=random.randrange(100,333)
        sj = f"{sj}{sj13}"  #13位时间戳
        ####      花都泊车       ######        
        ptmc = "1402"
        url_huadutc1 = f"https://uniapp.hdzhtc.cn/uniapp/2.0/order/getCarDebtList"
        headers_huadutc1 = {
            "Host":"uniapp.hdzhtc.cn",
            "Connection":"keep-alive",
            
            "Version":"1.0.37",
            "Session-Id":"",
            "content-type":"application/x-www-form-urlencoded",
            "source":"applet",
            "Accept-Encoding":"gzip,compress,br,deflate",
            "User-Agent":"Mozilla/5.0 (iPhone; CPU iPhone OS 17_3 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Mobile/15E148 MicroMessenger/8.0.49(0x18003137) NetType/WIFI Language/zh_CN"
            #"Referer":"https://servicewechat.com/wx9c593c01f6cbb840/43/page-frame.html"
        }
        data_huadutc1 = f"plateNumber={chepai1}&plateColor=0&pageNum=1&pageSize=10"
        try:
            r1 = requests.post(url=url_huadutc1, headers=headers_huadutc1, data=data_huadutc1)
            #r1 = requests.get(url=url_huadutc1, headers=headers_huadutc1)
            r1.raise_for_status()
        except:
            print(f"\n请求异常：{chepai}  {ptmc} \n")
        else:
          r11 = r1.text
          dz = re.findall('(?<=parkRecordId\":\").*?(?=\")',r11)
          if dz == []:
            with open(rz100, "a", encoding="utf-8") as file:
                file.write(f"{ptmc}-车牌：{chepai}=={r11}\n\n")
          else:
            dz = dz[0]
            url_huadutc2 = f"https://uniapp.hdzhtc.cn/uniapp/2.0/parkrecord/getById?parkRecordId={dz}&recordCode="
            headers_huadutc2 = {
                "Host":"uniapp.hdzhtc.cn",
                "Connection":"keep-alive",
                "Version":"1.0.37",
                "Session-Id":"",
                "source":"applet",
                "content-type":"application/json",
                "Accept-Encoding":"gzip,compress,br,deflate",
                "User-Agent":"Mozilla/5.0 (iPhone; CPU iPhone OS 17_3 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Mobile/15E148 MicroMessenger/8.0.49(0x18003137) NetType/WIFI Language/zh_CN"
            }
            #r2 = requests.post(url=url_huadutc2, headers=headers_huadutc2, json=data_huadutc2)
            try:
                r2 = requests.get(url=url_huadutc2, headers=headers_huadutc2)
                r2.raise_for_status()
            except:
                print(f"\n请求异常：{chepai}  {ptmc}\n")
            else:
              r22 = r2.text
              dz = re.findall('(?<=parkName\":\").*?(?=\")',r22)
              dz1 = re.findall('(?<=areaName\":\").*?(?=\")',r22)
              dz2 = re.findall('(?<=parkAddress\":\").*?(?=\")',r22)
              sj = re.findall('(?<=entryTimeStr\":\").*?(?=\")',r22)
              tl = re.findall('(?<=exitTimeStr\":\").*?(?=\")',r22)
              if sj == []:
                  sj ="时间未知"
              else:
                  sj = sj[0]
              if tl == []:
                  print
              else:
                  tl = tl[0]
              if dz == []:
                  print
              else:
                  dz = dz[0]
              if dz1 == []:
                  print
              else:
                  dz1 = dz1[0]
              if dz2 == []:
                  print
              else:
                  dz2 = dz2[0]
              text = f"平台：{ptmc}\n车牌：{chepai}\n地址：{dz}===>{dz1}\n地址：{dz2}\n入场：{sj}\n停留：{tl}\n"
              print(text)
              检测结果 = 发送检测(text, f"{ptmc}  {chepai}  {sj}")
              if 检测结果:
                  print(检测结果)
              
        """
        sj = (int(time.mktime(time.localtime(time.time()))))
        sj13=random.randrange(100,333)
        sj = f"{sj}{sj13}"  #13位时间戳
        """
######    广东增城         ######
        ptmc = "1403"
        dqsj = time.strftime('%Y-%m-%d',time.localtime(time.time()))
        url_zengchengtc1 = f"https://applet.gzzcjzsparking.cn/applet/2.0/order/getCarDebtList"
        headers_zengchengtc1 = {
            "Host":"applet.gzzcjzsparking.cn",
            "Connection":"keep-alive",
            
            "Session-Id":"",
            "content-type":"application/x-www-form-urlencoded",
            "Accept-Encoding":"gzip,compress,br,deflate",
            "User-Agent":"Mozilla/5.0 (iPhone; CPU iPhone OS 18_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Mobile/15E148 MicroMessenger/8.0.49(0x18003112) NetType/4G Language/zh_CN",
            #"Referer":"https://servicewechat.com/wxf216ad67000ddff5/53/page-frame.html"
        }
        data_zengchengtc1 = f"plateNumber={chepai1}&plateColor=0&date={dqsj}&pageNum=1&pageSize=20"
        try:
            r1 = requests.post(url=url_zengchengtc1, headers=headers_zengchengtc1, data=data_zengchengtc1)
            #r1 = requests.get(url=url_zengchengtc1, headers=headers_zengchengtc1)
            r1.raise_for_status()
        except:
            print(f"\n请求异常：{chepai}  {ptmc} \n")
        else:
            r11 = r1.text
            #print(r11)
            dz = re.findall('(?<=parkRecordId\":\").*?(?=\")',r11)
            if dz == []:
                with open(rz100, "a", encoding="utf-8") as file:
                    file.write(f"{ptmc}-车牌：{chepai}=={r11}\n\n")
            else:
                dz = dz[0]
                print(dz)
                url_zengchengtc2 = f"https://applet.gzzcjzsparking.cn/applet/2.0/parkrecord/getById?parkRecordId={dz}"
                headers_zengchengtc2 = {
                    "Host":"applet.gzzcjzsparking.cn",
                    "Connection":"keep-alive",
                    "Session-Id":"",
                    "content-type":"application/json",
                    "Accept-Encoding":"gzip,compress,br,deflate",
                    "User-Agent":"Mozilla/5.0 (iPhone; CPU iPhone OS 18_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Mobile/15E148 MicroMessenger/8.0.49(0x18003112) NetType/WIFI Language/zh_CN",
                    "Referer":"https://servicewechat.com/wxf216ad67000ddff5/53/page-frame.html"
                }
                try:
                    #r2 = requests.post(url=url_zengchengtc2, headers=headers_zengchengtc2, json=data_zengchengtc2)
                    r2 = requests.get(url=url_zengchengtc2, headers=headers_zengchengtc2)
                    r2.raise_for_status()
                except:
                    print(f"\n请求异常：{chepai}  {ptmc}\n")
                else:
                    r22 = r2.text
                    #print(r22)
                    dz = re.findall('(?<=parkName\":\").*?(?=\")',r22)
                    if dz == []:
                        dz = "未知"
                    else:
                        dz = dz[0]
                    sj = re.findall('(?<=entryTimeStr\":\").*?(?=\")',r22)
                    if sj == []:
                        sj = "未知"
                    else:
                        sj = sj[0]
                    tl = re.findall('(?<=parkTime\":\").*?(?=\")',r22)
                    if tl == []:
                        tl = "未知"
                    else:
                        tl = tl[0]
                    je = re.findall('(?<=money\":).*?(?=,)',r22)
                    if je == []:
                        je = "未知"
                    else:
                        je = je[0]
                    text = f"平台：{ptmc}\n车牌：{chepai}\n地址：{dz}\n入场：{sj}\n停留：{tl}\n金额：{je}\n\n"#"
                    print(text)
                    检测结果 = 发送检测(text, f"{ptmc}  {chepai}  {sj}")
                    if 检测结果:
                        print(检测结果)
                    
        """
        sj0 = (int(time.mktime(time.localtime(time.time()))))
        #sj13=random.randrange(100,333)
        #sj0 = f"{sj0}{sj13}"  #13位时间戳
        ######      勒流智泊       ######
        ptmc = "1404"
        url_leliuzb1 = f"https://park.leliuzhibo.com/rfwechat/merger/payment/get/toPay/record/page.do"
        headers_leliuzb1 = {
            "Host":"park.leliuzhibo.com",
            "Accept":"application/json, text/plain, */*",
            "timestamp":f"{sj0}",
            "Sec-Fetch-Site":"same-origin",
            "Accept-Language":"zh-CN,zh-Hans;q=0.9",
            "Accept-Encoding":"gzip, deflate, br",
            "Sec-Fetch-Mode":"cors",
            "token":"",
            "Origin":"https://park.leliuzhibo.com",
            
            "User-Agent":"Mozilla/5.0 (iPhone; CPU iPhone OS 17_3 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Mobile/15E148 MicroMessenger/8.0.49(0x18003137) NetType/4G Language/zh_CN",
            #"Referer":"https://park.leliuzhibo.com/rfwechat/pages/parkPayment/dist/static/searchPayment?openid=oi0Na5lokz1SaRurAPW68To5CGAA&_t=1719862392655",
            "Connection":"keep-alive",
            "Content-Type":"application/json;charset=UTF-8",
            "Sec-Fetch-Dest":"empty",
            "Cookie":f"{leliuyzm}"
        }
        data_leliuzb1 = {
            "plateNumber":chepai,
            "plateColor":"1",
            "pageNo":"1",
            "pageSize":"10"
        }
        try:
            r1 = requests.post(url=url_leliuzb1, headers=headers_leliuzb1, json=data_leliuzb1)
            #r1 = requests.get(url=url_leliuzb1, headers=headers_leliuzb1)
            r1.raise_for_status()
        except:
            print(f"\n请求异常：{chepai}  {ptmc} \n")
        else:
          r11 = r1.text
          #print(r11)
          dz = (re.findall(r"(?<=carParkId\":\").*?(?=\")", r11))
          if dz == []:
            with open(rz100, "a", encoding="utf-8") as file:
                file.write(f"{ptmc}-车牌：{chepai}=={r11}\n\n")
          else:
            dz = dz[0]
            sj = re.findall('(?<=enterTime\":\").*?(?=\")',r11)
            if sj == []:
              sj ="时间未知"
            else:
              sj = sj[0]
            url_leliuzb2 = f"https://park.leliuzhibo.com/rfwechat/a/getParkdeploy.do"
            headers_leliuzb2 = {
                "Host":"park.leliuzhibo.com",
                "Accept":"application/json, text/plain, */*",
                "timestamp":"1719863360",
                "Sec-Fetch-Site":"same-origin",
                "Accept-Language":"zh-CN,zh-Hans;q=0.9",
                "Accept-Encoding":"gzip, deflate, br",
                "Sec-Fetch-Mode":"cors",
                "token":"",
                "Origin":"https://park.leliuzhibo.com",
                
                "User-Agent":"Mozilla/5.0 (iPhone; CPU iPhone OS 17_3 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Mobile/15E148 MicroMessenger/8.0.49(0x18003137) NetType/4G Language/zh_CN",
                #"Referer":"https://park.leliuzhibo.com/rfwechat/pages/parkPayment/dist/static/paymentDetail?openid=oi0Na5lokz1SaRurAPW68To5CGAA&_t=1719863340759&plate=%E7%B2%A4E89751&plateColor=1&billId=63f34217ba8442779cdb31358b9d3769&isProtected=0",
                "Connection":"keep-alive",
                "Content-Type":"application/x-www-form-urlencoded;charset=UTF-8",
                "Sec-Fetch-Dest":"empty",
                "Cookie":f"{leliuyzm}"
            }
            data_leliuzb2 = f"pid={dz}"
            try:
                r2 = requests.post(url=url_leliuzb2, headers=headers_leliuzb2, data=data_leliuzb2)
                #r2 = requests.get(url=url_leliuzb2, headers=headers_leliuzb2)
                r2.raise_for_status()
            except:
                print(f"\n请求异常：{chepai}  {ptmc}\n")
            else:
              r22 = r2.text
              #print(r22)
              dz = re.findall('(?<=carParkName\":\").*?(?=\")',r22)
              dz1 = re.findall('(?<=parkLocation\":\").*?(?=\")',r22)
              dz2 = re.findall('(?<=address\":\").*?(?=\")',r22)
              jd = re.findall('(?<=longitude\":).*?(?=\})',r22)
              wd = re.findall('(?<=latitude\":).*?(?=\,)',r22)
              if dz == []:
                  dz = "未知"
              else:
                  dz = dz[0]
              if dz1 == []:
                  dz1 = "未知"
              else:
                  dz1 = dz1[0]
              if dz2 == []:
                  dz2 = "未知"
              else:
                  dz2 = dz2[0]
              if jd == []:
                  print
              else:
                  jd = jd[0]
              if wd == []:
                  print
              else:
                wd = wd[0]
              text = f"平台：{ptmc}\n车牌：{chepai}\n地址：{dz}==>{dz1}\n地址：{dz2}\n入场：{sj}\n经纬：{jd},{wd}\n"
              print(text)
              检测结果 = 发送检测(text, f"{ptmc}  {chepai}  {sj}")
              if 检测结果:
                  print(检测结果)
              

        sj0 = (int(time.mktime(time.localtime(time.time()))))
        #sj13=random.randrange(100,333)
        #sj0 = f"{sj0}{sj13}"  #13位时间戳
        ######       富居停车      ######
        ptmc = "1405"
        chepai2 = chepai[0]
        chepai2 = urllib.parse.quote(chepai2)
        chepai3 = chepai[1:]
        chepai2 = chepai2.lower()
        chepai2 = f"{chepai2}{chepai3}"
        #print(chepai2)
        url_fujutc1 = f"http://fjpay.fujuparking.com/ParkingPayment/ComputeParkingFee?licensePlate={chepai1}&parkingId="
        headers_fujutc1 = {
            "Host":"fjpay.fujuparking.com",
            "Cookie":f"SmartSystem_WeiXinUser_DefaultPlate={chepai2}; SmartSystem_WeiXinOpenId=oVrL_5qczRxZRQm6uA_-IbBH65sQ; SmartSystem_WeiXinUser_Request_CompnayId=1319483910338764801; ASP.NET_SessionId=5ztkqo1qhgyqc0kfkg2jyrd5",
            "Connection":"keep-alive",
            "Upgrade-Insecure-Requests":"1",
            "Accept":"text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
            "User-Agent":"Mozilla/5.0 (iPhone; CPU iPhone OS 17_3 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Mobile/15E148 MicroMessenger/8.0.49(0x18003137) NetType/WIFI Language/zh_CN",
            "Referer":"http://fjpay.fujuparking.com/ParkingPayment/LicensePlatePayment?RemindUserContent=%E8%AF%A5%E8%BD%A6%E8%BE%86%E6%89%BE%E4%B8%8D%E5%88%B0%E5%85%A5%E5%9C%BA%E8%AE%B0%E5%BD%95%E6%88%96%E5%B7%B2%E5%87%BA%E5%9C%BA%EF%BC%8C%E8%AF%B7%E6%A3%80%E6%9F%A5%E8%BD%A6%E7%89%8C%E6%98%AF%E5%90%A6%E6%AD%A3%E7%A1%AE%E6%88%96%E7%A8%8D%E5%90%8E%E5%86%8D%E8%AF%95",
            "Accept-Language":"zh-CN,zh-Hans;q=0.9",
            "Accept-Encoding":"gzip, deflate"
        }
        #r1 = requests.post(url=url_fujutc1, headers=headers_fujutc1, json=data_fujutc1)
        try:
            r1 = requests.get(url=url_fujutc1, headers=headers_fujutc1)
            r1.raise_for_status()
        except:
            print(f"\n请求异常：{chepai}  {ptmc} \n")
        else:
          r11 = r1.text
          dz  = re.findall('(?<=PKName" value=").*?(?=\")',r11)
          if dz == []:
            with open(rz100, "a", encoding="utf-8") as file:
                file.write(f"{ptmc}-车牌：{chepai}=={r11}\n\n")
          else:
            dz = dz[0]
            sj = re.findall('(?<=EntranceTime" value=").*?(?=\")',r11)
            if sj == []:
                sj ="时间未知"
            else:
                sj = sj[0]
            text = f"平台：{ptmc}\n车牌：{chepai}\n地址：{dz}\n入场：{sj}\n\n"
            print(text)
            检测结果 = 发送检测(text, f"{ptmc}  {chepai}  {sj}")
            if 检测结果:
                print(检测结果)
            

######       快停云      ######
        ptmc = "1405-2"
        url_kuaitingy1 = f"http://w.ankuai.net/ParkingPayment/CalculateParkingFee?licensePlate={chepai1}&parkingId="
        headers_kuaitingy1 = {
            "Host":"w.ankuai.net",
            "Cookie":f"SmartSystem_WeiXinOpenId=o3Kqm1R9Zdfh1Hp18_LVq_zFR8a0; SmartSystem_WeiXinUser_Request_CompnayId=1324706140338720769; SmartSystem_WeiXinUser_DefaultPlate={chepai2}; ASP.NET_SessionId=nas5vmhqodebn0jhygwxdq3z",
            "Connection":"keep-alive",
            "Upgrade-Insecure-Requests":"1",
            "Accept":"text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
            "User-Agent":"Mozilla/5.0 (iPhone; CPU iPhone OS 17_3 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Mobile/15E148 MicroMessenger/8.0.49(0x18003137) NetType/WIFI Language/zh_CN",
            "Referer":"http://w.ankuai.net/ParkingPayment/LicensePlatePayment?menuEnter=True&companyId=1324706140338720769&showAdvert=True",
            "Accept-Language":"zh-CN,zh-Hans;q=0.9",
            "Accept-Encoding":"gzip, deflate"
        }
        #r1 = requests.post(url=url_kuaitingy1, headers=headers_kuaitingy1, json=data_kuaitingy1)
        try:
            r1 = requests.get(url=url_kuaitingy1, headers=headers_kuaitingy1)
            r1.raise_for_status()
        except:
            print(f"\n请求异常：{chepai}  {ptmc} \n")
        else:
          r11 = r1.text
          dz  = re.findall('(?<=PKName" value=").*?(?=\")',r11)
          if dz == []:
            with open(rz100, "a", encoding="utf-8") as file:
                file.write(f"{ptmc}-车牌：{chepai}=={r11}\n\n")
          else:
            dz = dz[0]
            sj = re.findall('(?<=EntranceTime" value=").*?(?=\")',r11)
            if sj == []:
                sj ="时间未知"
            else:
                sj = sj[0]
            text = f"平台：{ptmc}\n车牌：{chepai}\n地址：{dz}\n入场：{sj}\n\n"
            print(text)
            检测结果 = 发送检测(text, f"{ptmc}  {chepai}  {sj}")
            if 检测结果:
                print(检测结果)
            
    
        sj10 = (int(time.mktime(time.localtime(time.time()))))#时间戳
        sj13=random.randrange(100,333)#随礼3位数
        sj13 = f"{sj10}{sj13}"  #13位时间戳组合
######      佛山罗村停车       ######
        
        ptmc = "1406"
        url_fslctc1 = f"https://sast666.com/RoadsideSmallProgramGeneral/roadsideParkingRecords/byParkNameGetNotPayOrder?parkName={chepai1}&pushAppletType=LittleDingCityParking&startRow=1&endRow=50"
        headers_fslctc1 = {
            "Host":"sast666.com",
            "Connection":"keep-alive",
            "content-type":"application/json",
            "Accept-Encoding":"gzip,compress,br,deflate",
            "User-Agent":"Mozilla/5.0 (iPhone; CPU iPhone OS 17_6_1 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Mobile/15E148 MicroMessenger/8.0.49(0x18003112) NetType/WIFI Language/zh_CN",
            #"Referer":"https://servicewechat.com/wxfade1b0180bacc71/169/page-frame.html"
        }
        #r1 = requests.post(url=url_fslctc1, headers=headers_fslctc1, json=data_fslctc1)
        try:
            r1 = requests.get(url=url_fslctc1, headers=headers_fslctc1)
            r1.raise_for_status()
        except:
            print(f"\n请求异常：{chepai}  {ptmc} \n")
        else:
          r11 = r1.text
        #print(r11)
          dz = re.findall('(?<=id\":\").*?(?=\")',r11)
          if dz == []:
            with open(rz100, "a", encoding="utf-8") as file:
                file.write(f"{ptmc}-车牌：{chepai}=={r11}\n\n")
          else:
            dz = dz[0]
            sj = re.findall('(?<=inTime\":\").*?(?=\")',r11)
            if sj == []:
                sj = "时间未知"
            else:
                sj = sj[0]
            tl = re.findall('(?<=carStopTime\":\").*?(?=\")',r11)
            je = re.findall('(?<=outTime\":\").*?(?=\")',r11)
            if tl == []:
                tl = "时间未知"
            else:
                tl = tl[0]
            if je == []:
                je = "未知金额"
            else:
                je = je[0]
            dz1 = re.findall('(?<=street\":\").*?(?=\")',r11)
            if dz1 == []:
                print
            else:
                dz1 = dz1[0]
            url_fslctc2 = f"https://sast666.com/RoadsideSmallProgramGeneral/roadsideParkingRecords/onTheBasisOfId?Id={dz}"
            headers_fslctc2 = {
                "Host":"sast666.com",
                "Connection":"keep-alive",
                "content-type":"application/x-www-form-urlencoded",
                "Accept-Encoding":"gzip,compress,br,deflate",
                "User-Agent":"Mozilla/5.0 (iPhone; CPU iPhone OS 17_6_1 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Mobile/15E148 MicroMessenger/8.0.49(0x18003112) NetType/WIFI Language/zh_CN",
                #"Referer":"https://servicewechat.com/wxfade1b0180bacc71/169/page-frame.html",
            }
            #r2 = requests.post(url=url_fslctc2, headers=headers_fslctc2, json=data_fslctc2)
            try:
                r2 = requests.get(url=url_fslctc2, headers=headers_fslctc2)
                r2.raise_for_status()
            except:
                print(f"\n请求异常：{chepai}  {ptmc}\n")
            else:
              r22 = r2.text
              dz = re.findall('(?<=ParkName\":\").*?(?=\")',r22)
              if dz == []:
                print
              else:
                dz = dz[0]
              zp = re.findall('(?<=DriveEnter\":\").*?(?=\")',r22)
              if zp == []:
                print
              else:
                zp = zp[0]
              text = f"平台：{ptmc}\n车牌：{chepai}\n地址：{dz1}-{dz}\n入场：{sj}\n离开：{je}\n停留：{tl}\n照片：{zp}\n\n"
              print(text)
              检测结果 = 发送检测(text, f"{ptmc}  {chepai}  {sj}")
              if 检测结果:
                  print(检测结果)
              

        sj10 = (int(time.mktime(time.localtime(time.time()))))#时间戳
        sj13=random.randrange(100,333)#随礼3位数
        sj13 = f"{sj10}{sj13}"  #13位时间戳组合
######       大良智泊      ######
        ptmc = "1407"
        url_dlzbtc1 = f"https://klapi.clouparking.cn/trade/all"
        headers_dlzbtc1 = {
            "Host":"klapi.clouparking.cn",
            "Connection":"keep-alive",
            
            "content-type":"application/json",
            "Accept-Encoding":"gzip,compress,br,deflate",
            "User-Agent":"Mozilla/5.0 (iPhone; CPU iPhone OS 17_6_1 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Mobile/15E148 MicroMessenger/8.0.49(0x18003112) NetType/WIFI Language/zh_CN",
            "Referer":"https://servicewechat.com/wx67ff7fcb0f6a6e08/124/page-frame.html"
        }
        data_dlzbtc1 = {
            "AppId":"2021033115330001",
            "Nonce":sj13,
            "pagenum":1,
            "pagesize":2000,
            "UseID":"0",
            "berthordertype":0,
            "orderstatus":3,
            "usecarnumber":chepai,
            "Sign":"ddhxbIdqQxl51KQ67dR/XKCzAZqBDrK7aXDNcGSNL4o="
        }
        try:
            r1 = requests.post(url=url_dlzbtc1, headers=headers_dlzbtc1, json=data_dlzbtc1)
        #r1 = requests.get(url=url_dlzbtc1, headers=headers_dlzbtc1)
            r1.raise_for_status()
        except:
            print(f"\n请求异常：{chepai}  {ptmc} \n")
        else:
          r11 = r1.text
        #print(r11)
          dz = re.findall('(?<=road_name\":\").*?(?=\")',r11)
          if dz == []:
            with open(rz100, "a", encoding="utf-8") as file:
                file.write(f"{ptmc}-车牌：{chepai}=={r11}\n\n")
          else:
            dz = dz[0]
            sj = re.findall('(?<=berthstartparkingtimestr\":\").*?(?=\")',r11)
            if sj == []:
                sj = "时间未知"
            else:
                sj = sj[0]
            tl = re.findall('(?<="parkingtime\":).*?(?=\,)',r11)
            je = re.findall('(?<=berthendparkingtimestr\":\").*?(?=\")',r11)
            if tl == []:
                tl = "时间未知"
            else:
                tl = tl[0]
            if je == []:
                je = "未知金额"
            else:
                je = je[0]
            text = f"平台：{ptmc}\n车牌：{chepai}\n地址：{dz}\n入场：{sj}\n离开：{je}\n停留：{tl}分钟\n找：https://klapi.clouparking.cn/Berth/Rule\n\n"
            print(text)
            检测结果 = 发送检测(text, f"{ptmc}  {chepai}  {sj}")
            if 检测结果:
                print(检测结果)
            
        
        sj10 = (int(time.mktime(time.localtime(time.time()))))#时间戳
        sj13=random.randrange(100,333)#随礼3位数
        sj13 = f"{sj10}{sj13}"  #13位时间戳组合
######     揭阳榕城泊车        ######
        ptmc = "1408"
        plate_color = 2 if len(chepai) == 8 else 0
        url_广东揭阳榕城 = f"https://wechat-ydy.jyrcbc.com/wechat/2.0/order/getCarDebtList?pageNum=1&pageSize=5&plateNumber={chepai1}&plateColor={plate_color}"
        headers_广东揭阳榕城 = {
            "Host":"wechat-ydy.jyrcbc.com",
            "Version":"1.0.0",
            "Sec-Fetch-Site":"same-origin",
            "Accept-Language":"zh-CN,zh-Hans;q=0.9",
            "Accept-Encoding":"gzip, deflate, br",
            "Sec-Fetch-Mode":"cors",
            "Accept":"application/json, text/plain, */*",
            "Origin":"https://wechat-ydy.jyrcbc.com",
            "User-Agent":uatou[random.randrange(0,585)].strip(),
            #"Referer":"https://wechat-ydy.jyrcbc.com/payOwe?plateNumber=%E7%B2%A4AA99999&plateColor=2",
            "Session-Id":"undefined",
            
            "Connection":"keep-alive",
            "Sec-Fetch-Dest":"empty"
        }
        try:
            r = requests.post(url=url_广东揭阳榕城, headers=headers_广东揭阳榕城)
            #r = requests.get(url=url_广东揭阳榕城, headers=headers_广东揭阳榕城)
            r.raise_for_status()
        except:
            print(f"\n请求异常：广东揭阳榕城")#{chepai}  {ptmc}\n")
        else:
            r = r.text
            #print(f"广东揭阳榕城\n{r}")
            with open(rz100, "a", encoding="utf-8") as file:
                file.write(f"{ptmc}-车牌：{chepai}=={r}\n\n")
            if "parkRecordId" in r:
                dz = re.findall('(?<=parkRecordId\":\").*?(?=\")',r)
                sj = re.findall('(?<=entryTime\":\").*?(?=\")',r)
                lk = re.findall('(?<=exitTime\":\").*?(?=\")',r)
                tl = re.findall('(?<=parkName\":\").*?(?=\")',r)
                parkRecordId = dz[0] if dz else "未知"
                #print(parkRecordId)
                if parkRecordId != "未知":
                    url_广东揭阳榕城2 = f"https://wechat-ydy.jyrcbc.com/wechat/2.0/parkrecord/getById?parkRecordId={parkRecordId}"
                    headers_广东揭阳榕城2 = {
                        "Host":"wechat-ydy.jyrcbc.com",
                        "Version":"1.0.0",
                        "Sec-Fetch-Site":"same-origin",
                        "Accept-Language":"zh-CN,zh-Hans;q=0.9",
                        "Accept-Encoding":"gzip, deflate, br",
                        "Sec-Fetch-Mode":"cors",
                        "Accept":"application/json, text/plain, */*",
                        "Session-Id":"undefined",
                        "User-Agent":uatou[random.randrange(0,585)].strip(),
                        "Connection":"keep-alive",
                        #"Referer":"https://wechat-ydy.jyrcbc.com/pay?parkRecordId=1824457917439443729",
                        "Sec-Fetch-Dest":"empty"
                    }
                    try:
                        #r2 = requests.post(url=url_广东揭阳榕城2, headers=headers_广东揭阳榕城2, json=data_广东揭阳榕城2)
                        r2 = requests.get(url=url_广东揭阳榕城2, headers=headers_广东揭阳榕城2)
                        r2.raise_for_status()
                    except:
                        print(f"\n请求异常：广东揭阳榕城")#{chepai}  {ptmc}\n")
                    else:
                        r2 = r2.text
                        #print(f"广东揭阳榕城\n{r2}")
                        dz = re.findall('(?<=parkName\":\").*?(?=\")',r2)
                        tl = re.findall('(?<=parkTime\":\").*?(?=\")',r2)
                地址 = dz[0] if dz != [] else "未知"
                时间 = sj[0] if sj != [] else "未知"
                离开 = lk[0] if lk != [] else "未知"
                停留 = tl[0] if tl != [] else "未知"
                text = f"平台：{ptmc}\n车牌：{chepai}\n地址：广东揭阳榕城区{地址}\n入场：{时间}\n离开：{离开}\n停留：{停留}\n\n"
                print(text)
                检测结果 = 发送检测(text, f"{ptmc}  {chepai}  {sj}")
                if 检测结果:
                    print(检测结果)
        

        sj10 = (int(time.mktime(time.localtime(time.time()))))#时间戳
        sj13=random.randrange(100,333)#随礼3位数
        sj13 = f"{sj10}{sj13}"  #13位时间戳组合
######      湛江智慧停车       ######
        ptmc = "1409"
        url_zjzhtc1 = f"https://public.zjtingche.com/api/charge/v2/api/parkOrders/msp/plateNo?plateNo={chepai1}&plateColor=&dealerId=103&plateAreaType=0"
        headers_zjzhtc1 = {
            "Host":"public.zjtingche.com",
            "Authorization":"",
            "Sec-Fetch-Site":"same-origin",
            "Accept-Language":"zh-CN,zh-Hans;q=0.9",
            "Accept-Encoding":"gzip, deflate, br",
            "Sec-Fetch-Mode":"cors",
            "Accept":"application/json, text/plain, */*",
            "ClientType":"2",
            "User-Agent":"Mozilla/5.0 (iPhone; CPU iPhone OS 17_6_1 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Mobile/15E148 MicroMessenger/8.0.49(0x18003112) NetType/WIFI Language/zh_CN",
            "Referer":"https://public.zjtingche.com/",
            "CustomPayload":zjzhtcyzm,
            "Connection":"keep-alive",
            "Sec-Fetch-Dest":"empty",
            #"Cookie":"BMAP_SECKEY=xkmf-Me6Wt3zTv7S1eGpTVuPWXmB4iZuMrm9DNJZQ-dlv8CJ_VpDgWSSTD41yvPtedse7ReW75n6D2eTfla_BLJlslowfkCZb0lhvBJsLuuRFrCQ_lDIZ6_G7fo3_M-L-zTGFqEnX33CeHtdQWv2YKB26WjufDpv3WEJAHc85cY; SECKEY_ABVK=8uFnO2mmUM6omVhzTSvxnCUUIR7cT5d7m14zz/FtFAw%3D"
        }
        #r1 = requests.post(url=url_zjzhtc1, headers=headers_zjzhtc1, json=data_zjzhtc1)
        try:
            r1 = requests.get(url=url_zjzhtc1, headers=headers_zjzhtc1)
            r1.raise_for_status()
        except:
            print(f"\n请求异常：{chepai}  {ptmc} \n")
        else:
          r11 = r1.text
        #print(r11)
          dz = re.findall('(?<=parkId\":).*?(?=\,)',r11)
          dz = dz[0] if dz != [] else "null"
          if dz == "null":
            with open(rz100, "a", encoding="utf-8") as file:
                file.write(f"{ptmc}-车牌：{chepai}=={r11}\n\n")
          else:
            sj = re.findall('(?<=uniqueId\":\").*?(?=\")',r11)
            if sj == []:
                sj = "时间未知"
            else:
                sj = sj[0]
            url_zjzhtc2 = f"https://public.zjtingche.com/api/charge/v2/api/parkOrders/msp/detail"
            headers_zjzhtc2 = {
                "Host":"public.zjtingche.com",
                "Connection":"keep-alive",
                "Accept":"application/json, text/plain, */*",
                "Authorization":"",
                "Sec-Fetch-Site":"same-origin",
                "Accept-Language":"zh-CN,zh-Hans;q=0.9",
                "Accept-Encoding":"gzip, deflate, br",
                "Sec-Fetch-Mode":"cors",
                "Content-Type":"application/json",
                "Origin":"https://public.zjtingche.com",
                "ClientType":"2",
                "User-Agent":"Mozilla/5.0 (iPhone; CPU iPhone OS 17_6_1 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Mobile/15E148 MicroMessenger/8.0.49(0x18003112) NetType/WIFI Language/zh_CN",
                "Referer":"https://public.zjtingche.com/",
                "CustomPayload":zjzhtcyzm,
                
                "Sec-Fetch-Dest":"empty",
                #"Cookie":"BMAP_SECKEY=xkmf-Me6Wt3zTv7S1eGpTVuPWXmB4iZuMrm9DNJZQ-dlv8CJ_VpDgWSSTD41yvPtedse7ReW75n6D2eTfla_BLJlslowfkCZb0lhvBJsLuuRFrCQ_lDIZ6_G7fo3_M-L-zTGFqEnX33CeHtdQWv2YKB26WjufDpv3WEJAHc85cY; SECKEY_ABVK=8uFnO2mmUM6omVhzTSvxnCUUIR7cT5d7m14zz/FtFAw%3D"
            }
            data_zjzhtc2 = {
                "uniqueId":sj,
                "parkId":dz,
                "dealerId":"103",
                "couponCodes":[],
                "isUseCoupon":1
            }
            try:
                r2 = requests.post(url=url_zjzhtc2, headers=headers_zjzhtc2, json=data_zjzhtc2)
            #r2 = requests.get(url=url_zjzhtc2, headers=headers_zjzhtc2)
                r2.raise_for_status()
            except:
                print(f"\n请求异常：{chepai}  {ptmc}\n")
            else:
              r22 = r2.text
              dz = re.findall('(?<=parkAddr\":\").*?(?=\")',r22)
              sj = re.findall('(?<=parkStartTime\":\").*?(?=\")',r22)
              tl = re.findall('(?<=parkTimeText\":\").*?(?=\")',r22)
              je = re.findall('(?<=parkEndTime\":\").*?(?=\")',r22)
              if dz == []:
                print
              else:
                dz = dz[0]
              if sj == []:
                sj = "时间未知"
              else:
                sj = sj[0]
              if tl == []:
                tl = "时间未知"
              else:
                tl = tl[0]
              if je == []:
                je = "未知金额"
              else:
                je = je[0]
              dz1 = []
              url_zjzhtc3 = f"https://public.zjtingche.com/api/charge/v2/api/parkOrderAppeals/msp?parkId=1339&uniqueId=CLOUD1061287676581642241"
              headers_zjzhtc3 = {
                "Host":"public.zjtingche.com",
                "Authorization":"",
                "Sec-Fetch-Site":"same-origin",
                "Accept-Language":"zh-CN,zh-Hans;q=0.9",
                "Accept-Encoding":"gzip, deflate, br",
                "Sec-Fetch-Mode":"cors",
                "Accept":"application/json, text/plain, */*",
                "ClientType":"2",
                "User-Agent":"Mozilla/5.0 (iPhone; CPU iPhone OS 17_6_1 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Mobile/15E148 MicroMessenger/8.0.49(0x18003112) NetType/WIFI Language/zh_CN",
                "Referer":"https://public.zjtingche.com/",
                "CustomPayload":zjzhtcyzm,
                "Connection":"keep-alive",
                "Sec-Fetch-Dest":"empty",
                #"Cookie":"BMAP_SECKEY=xkmf-Me6Wt3zTv7S1eGpTVuPWXmB4iZuMrm9DNJZQ-dlv8CJ_VpDgWSSTD41yvPtedse7ReW75n6D2eTfla_BLJlslowfkCZb0lhvBJsLuuRFrCQ_lDIZ6_G7fo3_M-L-zTGFqEnX33CeHtdQWv2YKB26WjufDpv3WEJAHc85cY; SECKEY_ABVK=8uFnO2mmUM6omVhzTSvxnCUUIR7cT5d7m14zz/FtFAw%3D",
              }
            #r3 = requests.post(url=url_zjzhtc3, headers=headers_zjzhtc3, json=data_zjzhtc3)
              try:
                  r3 = requests.get(url=url_zjzhtc3, headers=headers_zjzhtc3)
                  r3.raise_for_status()
              except:
                  print(f"\n请求异常：{chepai}  {ptmc}\n")
              else:
                r33 = r3.text
                dz1 = re.findall('(?<=parkName\":\").*?(?=\")',r33)
                if dz1 == []:
                    print
                else:
                    dz1 = dz1[0]
              text = f"平台：{ptmc}\n车牌：{chepai}\n地址：{dz}-{dz1}\n入场：{sj}\n离开：{je}\n停留：{tl}\n\n"
              print(text)
              检测结果 = 发送检测(text, f"{ptmc}  {chepai}  {sj}")
              if 检测结果:
                  print(检测结果)
              
######         番禺1410    ######
        ptmc = "1410"
        cpsl = len(chepai)#车牌数量长度
        if cpsl == 7:
            cpys = 0#蓝牌
            cpcd = 62
        if cpsl == 8:
            cpys = 2#绿牌
            cpcd = 63
        url_番禺 = f"https://app.pyzhbc.com/app/2.0/order/getCarDebtList"
        headers_番禺 = {
            "Host":"app.pyzhbc.com",
            "Connection":"keep-alive",
            #"Content-Length":str(cpcd),
            "Session-Id":"",
            "content-type":"application/x-www-form-urlencoded",
            "Ourclient":"zhht",
            "source":"applet",
            "Accept-Encoding":"gzip,compress,br,deflate",
            "User-Agent":uatou[random.randrange(0,585)].strip(),
            "Referer":"https://servicewechat.com/wx6c81da435786e023/22/page-frame.html"
        }
        data_番禺 = f"plateNumber={chepai1}&plateColor={cpys}&pageNum=1&pageSize=10"
 
        try:
            r = requests.post(url=url_番禺, headers=headers_番禺, data=data_番禺)
            #r = requests.get(url=url_番禺, headers=headers_番禺)
            r.raise_for_status()
        except:
            print(f"\n请求异常：番禺")#{chepai}  {ptmc}\n")
        else:
            r = r.text
            #print(f"番禺\n{r}")
            with open(rz100, "a", encoding="utf-8") as file:
                file.write(f"{ptmc}-车牌：{chepai}=={r}\n\n")
            dz = re.findall('(?<=parkRecordId\":\").*?(?=\")',r)
            if dz != []:
                sj = re.findall('(?<=entryTime\":\").*?(?=\")',r)
                lk = re.findall('(?<=updatedTime\":\").*?(?=\")',r)
                tl = re.findall('(?<=parkTime\":\").*?(?=\")',r)
                
                全部= ''
                if len(dz) >= 2:
                    if len(dz) == len(sj) == len(lk) == len(tl):
                        for i in range(len(dz)):
                            url_番禺2 = f"https://app.pyzhbc.com/app/2.0/parkrecord/getById?parkRecordId={dz[i]}&recordCode="
                            headers_番禺2 = {
                                "Host":"app.pyzhbc.com",
                                "Connection":"keep-alive",
                                #"Session-Id":"7fdab68006804c1d882e5e8b689e6991",
                                "source":"applet",
                                "Ourclient":"zhht",
                                "content-type":"application/json",
                                "Accept-Encoding":"gzip,compress,br,deflate",
                                "User-Agent":uatou[random.randrange(0,585)].strip(),
                                "Referer":"https://servicewechat.com/wx6c81da435786e023/22/page-frame.html"
                            }
                            try:
                                #r = requests.post(url=url_番禺2, headers=headers_番禺2, json=data_番禺2)
                                r = requests.get(url=url_番禺2, headers=headers_番禺2)
                                r.raise_for_status()
                            except:
                                print(f"\n请求异常：番禺2")#{chepai}  {ptmc}\n")
                            else:
                                r = r.text
                                #print(f"番禺2\n{r}")
                                dz1 = re.findall('(?<=parkAddress\":\").*?(?=\")',r)
                                dz1 = dz1[0] if dz != [] else dz[i]
                                全部 = f'{全部}地址：{dz1}\n入场：{sj[i]}\n离开：{lk[i]}\n停留：{tl[i]}\n'
                    else:
                        for i in range(len(dz) - 1):
                            url_番禺2 = f"https://app.pyzhbc.com/app/2.0/parkrecord/getById?parkRecordId={dz[i]}&recordCode="
                            headers_番禺2 = {
                                "Host":"app.pyzhbc.com",
                                "Connection":"keep-alive",
                                #"Session-Id":"7fdab68006804c1d882e5e8b689e6991",
                                "source":"applet",
                                "Ourclient":"zhht",
                                "content-type":"application/json",
                                "Accept-Encoding":"gzip,compress,br,deflate",
                                "User-Agent":uatou[random.randrange(0,585)].strip(),
                                "Referer":"https://servicewechat.com/wx6c81da435786e023/22/page-frame.html"
                            }
                            try:
                                #r = requests.post(url=url_番禺2, headers=headers_番禺2, json=data_番禺2)
                                r = requests.get(url=url_番禺2, headers=headers_番禺2)
                                r.raise_for_status()
                            except:
                                print(f"\n请求异常：番禺2")#{chepai}  {ptmc}\n")
                            else:
                                r = r.text
                                #print(f"番禺2\n{r}")
                                dz1 = re.findall('(?<=parkAddress\":\").*?(?=\")',r)
                                dz1 = dz1[0] if dz != [] else dz[i]
                                全部 = f'{全部}地址：{dz1}\n入场：{sj[i]}\n离开：{lk[i]}\n停留：{tl[i]}\n'
                url_番禺2 = f"https://app.pyzhbc.com/app/2.0/parkrecord/getById?parkRecordId={dz[0]}&recordCode="
                headers_番禺2 = {
                    "Host":"app.pyzhbc.com",
                    "Connection":"keep-alive",
                    #"Session-Id":"7fdab68006804c1d882e5e8b689e6991",
                    "source":"applet",
                    "Ourclient":"zhht",
                    "content-type":"application/json",
                    "Accept-Encoding":"gzip,compress,br,deflate",
                    "User-Agent":uatou[random.randrange(0,585)].strip(),
                    "Referer":"https://servicewechat.com/wx6c81da435786e023/22/page-frame.html"
                }
                try:
                    #r = requests.post(url=url_番禺2, headers=headers_番禺2, json=data_番禺2)
                    r = requests.get(url=url_番禺2, headers=headers_番禺2)
                    r.raise_for_status()
                except:
                    print(f"\n请求异常：番禺2")#{chepai}  {ptmc}\n")
                else:
                    r = r.text
                    #print(f"番禺2\n{r}")
                    dz = re.findall('(?<=parkAddress\":\").*?(?=\")',r)
                地址 = dz[0] if dz != [] else "未知"
                时间 = sj[0] if sj != [] else "未知"
                离开 = lk[0] if lk != [] else "未知"
                停留 = tl[0] if tl != [] else "未知"
                
                text = f"平台：{ptmc}--历史记录\n车牌：{chepai}\n地址：{地址}\n入场：{时间}\n离开：{离开}\n停留：{停留}\n\n全部记录：\n{全部}\n"
                print(text)
                检测结果 = 发送检测(text, f"{ptmc}  {chepai}  {时间}")
                if 检测结果:
                    print(检测结果)

    
        sj10 = (int(time.mktime(time.localtime(time.time()))))#时间戳
        sj13=random.randrange(100,333)#随礼3位数
        sj13 = f"{sj10}{sj13}"  #13位时间戳组合
######     管信云停车        ######
        ptmc = "1411"
        url_gxytc1 = f"https://public.gxkjtc.cn/api/charge/v2/api/parkOrders/msp/plateNo?plateNo={chepai1}&plateColor=&dealerId=0&plateAreaType=0"
        headers_gxytc1 = {
            "Host":"public.gxkjtc.cn",
            "Authorization":"",
            "Sec-Fetch-Site":"same-origin",
            "Accept-Language":"zh-CN,zh-Hans;q=0.9",
            "Accept-Encoding":"gzip, deflate, br",
            "Sec-Fetch-Mode":"cors",
            "Accept":"application/json, text/plain, */*",
            "ClientType":"2",
            "User-Agent":"Mozilla/5.0 (iPhone; CPU iPhone OS 17_3 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Mobile/15E148 MicroMessenger/8.0.49(0x18003112) NetType/WIFI Language/zh_CN",
            "Referer":"https://public.gxkjtc.cn/",
            "CustomPayload":gxyyzm,
            "Connection":"keep-alive",
            "Sec-Fetch-Dest":"empty",
            #"Cookie":"BMAP_SECKEY=GU9kU7bUhCuhOrqlxUmVoCrEF9XdK01hX0Ht2VXdpMNuq0uiliBRoulGUl7OCVQxc7RPgkRXIWhFPPA-jAA7gY6y1qlLDA5HFswcPvlFu-BK_AaJMwcRE9xheEG5sNeBRpx-GnGdFqKxmoIYAeeJdGZ_Heq4K_esAyaFFA3RIyI; SECKEY_ABVK=lC86N7IqyzbXefsCpIUgEUg/zcKAr3MdpPHbZtKz+4E%3D"
        }
        #r1 = requests.post(url=url_gxytc1, headers=headers_gxytc1, json=data_gxytc1)
        try:
            r1 = requests.get(url=url_gxytc1, headers=headers_gxytc1)
            r1.raise_for_status()
        except:
            print(f"\n请求异常：{chepai}  {ptmc} \n")
        else:
          r11 = r1.text
        #print(r11)
          dz = re.findall('(?<=uniqueId\":\").*?(?=\")',r11)
          dz1 = re.findall('(?<=parkId\":).*?(?=\,)',r11)
          if dz1 == []:
            print
          else:
            dz1 = dz1[0]
          if dz == []:
            with open(rz100, "a", encoding="utf-8") as file:
                file.write(f"{ptmc}-车牌：{chepai}=={r11}\n\n")
          else:
            dz = dz[0]
            #print(f"{dz}\n{dz1}")
            url_gxytc2 = f"https://public.gxkjtc.cn/api/charge/v2/api/parkOrderAppeals/msp?parkId={dz1}&uniqueId={dz}"
            headers_gxytc2 = {
                "Host":"public.gxkjtc.cn",
                "Authorization":"",
                "Sec-Fetch-Site":"same-origin",
                "Accept-Language":"zh-CN,zh-Hans;q=0.9",
                "Accept-Encoding":"gzip, deflate, br",
                "Sec-Fetch-Mode":"cors",
                "Accept":"application/json, text/plain, */*",
                "ClientType":"2",
                "User-Agent":"Mozilla/5.0 (iPhone; CPU iPhone OS 17_6_1 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Mobile/15E148 MicroMessenger/8.0.49(0x18003112) NetType/WIFI Language/zh_CN",
                "Referer":"https://public.gxkjtc.cn/",
                "CustomPayload":gxyyzm,
                "Connection":"keep-alive",
                "Sec-Fetch-Dest":"empty",
                #"Cookie":"BMAP_SECKEY=U6CBV99R6z4Tmd72jGEKTHVHHyN91e8Tid3qY4HURBOQi83hsOSXM0j71XP4o-AI54XfzFlh3vOTa67MFblPSgmSUy3YgfL5XGRx6X_B8lnYh2MadAb4Dy9IFEntPpAtR40VKwONlPvJuR0ovn40mUV7eibE8_y4X5dEdxxGNzLq6UTQ35MHoMV8NS1-C-CHe2f2tyqBukR2j1kRTzDH_w; SECKEY_ABVK=U6CBV99R6z4Tmd72jGEKTHVHHyN91e8Tid3qY4HURBNeY7nAox2VtM0R34KZjeszSqmRfKTkZN9pjt2+MCww3g%3D%3D",
            }
            #r2 = requests.post(url=url_gxytc2, headers=headers_gxytc2, json=data_gxytc2)
            try:
                r2 = requests.get(url=url_gxytc2, headers=headers_gxytc2)
                r2.raise_for_status()
            except:
                print(f"\n请求异常：{chepai}  {ptmc}\n")
            else:
              r22 = r2.text
              sj = re.findall('(?<=appealInTime\":\").*?(?=\")',r22)
              if sj == []:
                sj = "时间未知"
              else:
                sj = sj[0]
              tl = re.findall('(?<=parkTimeText\":\").*?(?=\")',r22)
              je = re.findall('(?<=appealOutTime\":\").*?(?=\")',r22)
              if tl == []:
                tl = "时间未知"
              else:
                tl = tl[0]
              if je == []:
                je = "未知时间"
              else:
                je = je[0]
              dz = re.findall('(?<=parkName\":\").*?(?=\")',r22)
              if dz == []:
                print
              else:
                dz = dz[0]
              text = f"平台：{ptmc}\n车牌：{chepai}\n地址：{dz}\n入场：{sj}\n离开：{je}\n停留：{tl}\n\n"
              print(text)
              检测结果 = 发送检测(text, f"{ptmc}  {chepai}  {sj}")
              if 检测结果:
                  print(检测结果)
              
    
        sj10 = (int(time.mktime(time.localtime(time.time()))))#时间戳
        sj13=random.randrange(100,333)#随礼3位数
        sj13 = f"{sj10}{sj13}"  #13位时间戳组合
######       肇庆鼎湖智泊      ######
        ptmc = "1412"
        url_zqdhzb1 = f"https://city.dinghuzb.com/gateway/app-front/parkingRecord/queryList"
        headers_zqdhzb1 = {
            "Host":"city.dinghuzb.com",
            "SESSIONNO":"",
            "Accept":"application/json, text/plain, */*",
            "primaryMechineCode":"",
            #"accessCertify":"7ec5f6031c81480f4cc71b7872e1bed4",
            "Sec-Fetch-Site":"same-origin",
            "pageSource":f"https://city.dinghuzb.com/h5/zhtc/index.html#/platePayment?V={sj13}",
            "Accept-Language":"zh-CN,zh-Hans;q=0.9",
            "Sec-Fetch-Mode":"cors",
            "Accept-Encoding":"gzip, deflate, br",
            "Origin":"https://city.dinghuzb.com",
            "Referer":"https://city.dinghuzb.com/h5/zhtc/index.html",
            "User-Agent":"Mozilla/5.0 (iPhone; CPU iPhone OS 17_6_1 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Mobile/15E148 MicroMessenger/8.0.49(0x18003112) NetType/WIFI Language/zh_CN",
            
            "Connection":"keep-alive",
            "topAccount":"1",
            "Sec-Fetch-Dest":"empty",
            "Content-Type":"application/json;charset=utf-8"
        }
        data_zqdhzb1 = {
            "carNo":chepai,
            "selectType":1,
            "carColor":"BU",
            "appType":"APP_ZB",
            "deviceType":3,
            "terminalType":"M",
            "appVersion":"jkzbpt.v3.0.0",
            "reqId":sj13,
            #"randomUserId":"73c80312-f412-4849-a2a1-89593b67162f"
        }
        try:
            r1 = requests.post(url=url_zqdhzb1, headers=headers_zqdhzb1, json=data_zqdhzb1)
        #r1 = requests.get(url=url_zqdhzb1, headers=headers_zqdhzb1)
            r1.raise_for_status()
        except:
            print(f"\n请求异常：{chepai}  {ptmc} \n")
        else:
          r11 = r1.text
        #print(r11)
          dz = re.findall('(?<=startTime\":).*?(?=\,)',r11)
          dz = dz[0] if dz != [] else "null"
          if dz == "null":
            with open(rz100, "a", encoding="utf-8") as file:
                file.write(f"{ptmc}-车牌：{chepai}=={r11}\n\n")
          else:
            sj = re.findall('(?<=parkName\":\").*?(?=\")',r11)
            if sj == []:
                sj = "时间未知"
            else:
                sj = sj[0]
            tl = re.findall('(?<=parkingTime\":\").*?(?=\")',r11)
            je = re.findall('(?<=realFee\":\").*?(?=\")',r11)
            if tl == []:
                tl = "时间未知"
            else:
                tl = tl[0]
            if je == []:
                je = "未知金额"
            else:
                je = je[0]
            text = f"平台：{ptmc}\n车牌：{chepai}\n地址：{dz}\n入场：{sj}\n\n"
            print(text)
            检测结果 = 发送检测(text, f"{ptmc}  {chepai}  {sj}")
            if 检测结果:
                print(检测结果)
            
    
        sj10 = (int(time.mktime(time.localtime(time.time()))))#时间戳
        sj13=random.randrange(100,333)#随礼3位数
        sj13 = f"{sj10}{sj13}"  #13位时间戳组合
######    东莞智能云         ######
        ptmc = "1413"
        url_dgzny1 = f"http://pay.yuebozn.com/wx/cloudPark/searchTempCar?carNo={chepai1}&treatmentID="
        headers_dgzny1 = {
            "Host":"pay.yuebozn.com",
            "Accept-Encoding":"gzip, deflate",
            #"Cookie":"JSESSIONID=C20272704E6303510A13479868776020; openId=oGEOk1Gpuw4JISomUNk8yEdUeIlM",
            "Connection":"keep-alive",
            "Accept":"application/json, text/javascript, */*; q=0.01",
            "User-Agent":"Mozilla/5.0 (iPhone; CPU iPhone OS 18_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Mobile/15E148 MicroMessenger/8.0.49(0x18003112) NetType/WIFI Language/zh_CN",
            #"Referer":"http://pay.yuebozn.com/wx/cloudPark/index;jsessionid=C20272704E6303510A13479868776020",
            "Accept-Language":"zh-CN,zh-Hans;q=0.9",
            "X-Requested-With":"XMLHttpRequest"
        }
        #r1 = requests.post(url=url_dgzny1, headers=headers_dgzny1, json=data_dgzny1)
        try:
            r1 = requests.get(url=url_dgzny1, headers=headers_dgzny1)
            r1.raise_for_status()
        except:
            print(f"\n请求异常：{chepai}  {ptmc} \n")
        else:
          r11 = r1.text
        #print(r11)
          dz = re.findall('(?<=userId\":\").*?(?=\")',r11)
          if dz == []:
            with open(rz100, "a", encoding="utf-8") as file:
                file.write(f"{ptmc}-车牌：{chepai}=={r11}\n\n")
          else:
            dz = dz[0]
            url_dgzny2 = f"http://pay.yuebozn.com/wx/cloudPark/parkPay?id={dz}"
            headers_dgzny2 = {
                "Host":"pay.yuebozn.com",
                "Cookie":"carNo=%u7CA4SG1730; JSESSIONID=C20272704E6303510A13479868776020; openId=oGEOk1Gpuw4JISomUNk8yEdUeIlM",
                "Connection":"keep-alive",
                "Upgrade-Insecure-Requests":"1",
                "Accept":"text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
                "User-Agent":"Mozilla/5.0 (iPhone; CPU iPhone OS 18_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Mobile/15E148 MicroMessenger/8.0.49(0x18003112) NetType/WIFI Language/zh_CN",
                "Referer":"http://pay.yuebozn.com/wx/cloudPark/index",
                "Accept-Language":"zh-CN,zh-Hans;q=0.9",
                "Accept-Encoding":"gzip, deflate",
            }
            #r2 = requests.post(url=url_dgzny2, headers=headers_dgzny2, json=data_dgzny2)
            try:
                r2 = requests.get(url=url_dgzny2, headers=headers_dgzny2)
                r2.raise_for_status()
            except:
                print(f"\n请求异常：{chepai}  {ptmc}\n")
            else:
              r22 = r2.text
            #print(r22)
              dz = re.findall('(?<=停车位置<span>).*?(?=\<)',r22)
              if dz == []:
                dz = "未知"
              else:
                dz = dz[0]
              sj = re.findall('(?<=入场时间<span>).*?(?=\<)',r22)
              if sj == []:
                sj = "时间未知"
              else:
                sj = sj[0]
              tl = re.findall('(?<=停车时长<span>).*?(?=\<)',r22)
              if tl == []:
                tl = "时间未知"
              else:
                tl = tl[0]
              je = re.findall('(?<=应缴费用<span>¥).*?(?=\<)',r22)
              if je == []:
                je = "未知金额"
              else:
                je = je[0]
              text = f"平台：{ptmc}\n车牌：{chepai}\n地址：{dz}\n入场：{sj}\n停留：{tl}\n金额：{je}\n\n"
              print(text)
              检测结果 = 发送检测(text, f"{ptmc}  {chepai}  {sj}")
              if 检测结果:
                  print(检测结果)
              

        sj10 = (int(time.mktime(time.localtime(time.time()))))#时间戳
        sj13=random.randrange(100,333)#随礼3位数
        sj13 = f"{sj10}{sj13}"  #13位时间戳组合
######      广东韶关翁源       ######
        ptmc = "1414"
        cpsl = len(chepai)#车牌数量长度
        if cpsl == 7:
            cpys = 1#蓝牌
        if cpsl == 8:
            cpys = 5#绿牌
        url_gdsgwengyuan1 = f"https://api.hikspark.com/charge/v2/api/parkOrders/msp?pageNo=1&pageSize=9999&requestType=2&plateNo={chepai1}&plateColor={cpys}"
        headers_gdsgwengyuan1 = {
            "Host":"api.hikspark.com",
            "Connection":"keep-alive",
            "CustomPayload":gdsgwengyuanyzm,
            "content-type":"application/json",
            "ClientType":"8",
            "Accept-Encoding":"gzip,compress,br,deflate",
            "User-Agent":"Mozilla/5.0 (iPhone; CPU iPhone OS 18_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Mobile/15E148 MicroMessenger/8.0.49(0x18003112) NetType/WIFI Language/zh_CN",
            "Referer":"https://servicewechat.com/wx14edb35f4a3cba92/23/page-frame.html"
        }
        #r1 = requests.post(url=url_gdsgwengyuan1, headers=headers_gdsgwengyuan1, json=data_gdsgwengyuan1)
        try:
            r1 = requests.get(url=url_gdsgwengyuan1, headers=headers_gdsgwengyuan1)
            r1.raise_for_status()
        except:
            print(f"\n请求异常：{chepai}  {ptmc} \n")
        else:
          r11 = r1.text
        #print(r11)
          dz = re.findall('(?<=parkId\":).*?(?=\,)',r11)
          if dz == []:
            with open(rz100, "a", encoding="utf-8") as file:
                file.write(f"{ptmc}-车牌：{chepai}=={r11}\n\n")
          else:
            dz = dz[0]
            sj = re.findall('(?<=parkStartTime\":\").*?(?=\")',r11)
            if sj == []:
                sj = "时间未知"
            else:
                sj = sj[0]
            url_gdsgwengyuan2 = f"https://szhik.hikspark.com/citykit-data/hik/park/get?parkId={dz}"
            headers_gdsgwengyuan2 = {
                "Host":"szhik.hikspark.com",
                "Connection":"keep-alive",
                "sid":"njxsmna",
                "content-type":"application/json",
                "pid":"wgyr",
                "Accept-Encoding":"gzip,compress,br,deflate",
                "User-Agent":"Mozilla/5.0 (iPhone; CPU iPhone OS 18_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Mobile/15E148 MicroMessenger/8.0.49(0x18003112) NetType/WIFI Language/zh_CN",
                "Referer":"https://servicewechat.com/wx14edb35f4a3cba92/23/page-frame.html",
            }
            #r2 = requests.post(url=url_gdsgwengyuan2, headers=headers_gdsgwengyuan2, json=data_gdsgwengyuan2)
            try:
                r2 = requests.get(url=url_gdsgwengyuan2, headers=headers_gdsgwengyuan2)
                r2.raise_for_status()
            except:
                print(f"\n请求异常：{chepai}  {ptmc}\n")
            else:
              r22 = r2.text
              dz = re.findall('(?<=parkName\":\").*?(?=\")',r22)
              dz1 = re.findall('(?<=parkingAddress\":\").*?(?=\")',r22)
              if dz == []:
                dz = "未知"
              else:
                dz = dz[0]
              if dz1 == []:
                dz1 = "未知"
              else:
                dz1 = dz1[0]
              jd = re.findall('(?<=longitude\":).*?(?=\,)',r22)
              wd = re.findall('(?<=latitude\":).*?(?=\,)',r22)
              if jd == []:
                jd = "未知"
              else:
                jd = jd[0]
              if wd == []:
                wd = "未知"
              else:
                wd = wd[0]
              text = f"平台：{ptmc}\n车牌：{chepai}\n地址：{dz}\n地址：{dz1}\n入场：{sj}\n经纬度：{jd},{wd}\n\n"
              print(text)
              检测结果 = 发送检测(text, f"{ptmc}  {chepai}  {sj}")
              if 检测结果:
                  print(检测结果)
              
        """
        sj10 = (int(time.mktime(time.localtime(time.time()))))#时间戳
        sj13=random.randrange(100,333)#随礼3位数
        sj13 = f"{sj10}{sj13}"  #13位时间戳组合
######       深圳纵停车      ######
        ptmc = "1415"
        url_szztc1 = f"https://ai.ghparking.com/wechat231018/wx/pay/getZtGhtZGHPrePayOrder"
        headers_szztc1 = {
            "Host":"ai.ghparking.com",
            "Accept":"application/json, text/plain, */*",
            "Sec-Fetch-Site":"same-origin",
            "ztcId":szztcyzm,
            "Accept-Language":"zh-CN,zh-Hans;q=0.9",
            "Sec-Fetch-Mode":"cors",
            "Accept-Encoding":"gzip, deflate, br",
            "Origin":"https://ai.ghparking.com",
            "User-Agent":"Mozilla/5.0 (iPhone; CPU iPhone OS 18_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Mobile/15E148 MicroMessenger/8.0.49(0x18003112) NetType/WIFI Language/zh_CN",
            #"Referer":"https://ai.ghparking.com/mp240524/?code=021mkxFa1zE4cI0parGa1vTR6r2mkxFO&state=123",
            
            "Connection":"keep-alive",
            "Content-Type":"application/json",
            "Sec-Fetch-Dest":"empty"
        }
        data_szztc1 = {
            "plate":chepai,
            "type":1
        }
        try:
            r1 = requests.post(url=url_szztc1, headers=headers_szztc1, json=data_szztc1)
        #r1 = requests.get(url=url_szztc1, headers=headers_szztc1)
            r1.raise_for_status()
        except:
            print(f"\n请求异常：{chepai}  {ptmc} \n")
        else:
          r11 = r1.text
        #print(r11)
          dz = re.findall('(?<=data\":\").*?(?=\")',r11)
          if dz ==[]:
            dz = "1"
          dz = dz[0]
          if dz == "1":
            with open(rz100, "a", encoding="utf-8") as file:
                file.write(f"{ptmc}-车牌：{chepai}=={r11}\n\n")
          else:
            url_szztc2 = f"https://ai.ghparking.com:8080/payapi/order/getPreChargeOrderVo?payUnique={dz}&type=1&useCoupon=false"
            headers_szztc2 = {
                "Host":"ai.ghparking.com:8080",
                "Sec-Fetch-Site":"same-site",
                "ztcId":szztcyzm,
                "Accept-Encoding":"gzip, deflate, br",
                "Sec-Fetch-Mode":"cors",
                "Accept-Language":"zh-CN,zh-Hans;q=0.9",
                "Origin":"https://ai.ghparking.com",
                "User-Agent":"Mozilla/5.0 (iPhone; CPU iPhone OS 18_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Mobile/15E148 MicroMessenger/8.0.49(0x18003112) NetType/WIFI Language/zh_CN",
                "Connection":"keep-alive",
                #"Referer":"https://ai.ghparking.com/",
                "Accept":"application/json, text/plain, */*",
                "Sec-Fetch-Dest":"empty",
            }
            #r2 = requests.post(url=url_szztc2, headers=headers_szztc2, json=data_szztc2)
            try:
                r2 = requests.get(url=url_szztc2, headers=headers_szztc2)
                r2.raise_for_status()
            except:
                print(f"\n请求异常：{chepai}  {ptmc}\n")
            else:
              r22 = r2.text
              dz = re.findall('(?<=parkName\":\").*?(?=\")',r22)
              if dz == []:
                dz = "未知"
              else:
                dz = dz[0]
              sj = re.findall('(?<=enterTime\":\").*?(?=\")',r22)
              if sj == []:
                sj = "时间未知"
              else:
                sj = sj[0]
              tl = re.findall('(?<=parkingTime\":\").*?(?=\")',r22)
              je = re.findall('(?<=actualPayment\":\").*?(?=\")',r22)
              if tl == []:
                tl = "时间未知"
              else:
                tl = tl[0]
              if je == []:
                je = "未知金额"
              else:
                je = je[0]
              text = f"平台：{ptmc}\n车牌：{chepai}\n地址：{dz}\n入场：{sj}\n停留：{tl}\n金额：{je}\n\n"
              print(text)
              检测结果 = 发送检测(text, f"{ptmc}  {chepai}  {sj}")
              if 检测结果:
                  print(检测结果)
              
        """
        sj10 = (int(time.mktime(time.localtime(time.time()))))#时间戳
        sj13=random.randrange(100,333)#随礼3位数
        sj13 = f"{sj10}{sj13}"  #13位时间戳组合
######     深圳耀停车        ######
        ptmc = "1416"
        url_szytc1 = f"http://wx.byznyt.cn/ParkingPayment/CalculateParkingFee?licensePlate={chepai1}&parkingId="
        headers_szytc1 = {
            "Host":"wx.byznyt.cn",
            "Cookie":"SmartSystem_WeiXinOpenId=oYS5w554MjnVnSO-tY5EjKvw47Eo; SmartSystem_WeiXinUser_Request_CompnayId=1244539591163801601; SmartSystem_WeiXinUser_DefaultPlate=%e7%b2%a4B99999; ASP.NET_SessionId=kz4lsmhdd4dnxufda51qzpvy",
            "Connection":"keep-alive",
            "Upgrade-Insecure-Requests":"1",
            "Accept":"text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
            "User-Agent":"Mozilla/5.0 (iPhone; CPU iPhone OS 18_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Mobile/15E148 MicroMessenger/8.0.49(0x18003112) NetType/WIFI Language/zh_CN",
            "Referer":"http://wx.byznyt.cn/ParkingPayment/LicensePlatePayment?menuEnter=True&companyId=1244539591163801601&showAdvert=True",
            "Accept-Language":"zh-CN,zh-Hans;q=0.9",
            "Accept-Encoding":"gzip, deflate"
        }
        #r1 = requests.post(url=url_szytc1, headers=headers_szytc1, json=data_szytc1)
        try:
            r1 = requests.get(url=url_szytc1, headers=headers_szytc1)
            r1.raise_for_status()
        except:
            print(f"\n请求异常：{chepai}  {ptmc} \n")
        else:
          r11 = r1.text
        #print(r11)
          dz = re.findall('(?<=PKName" value=").*?(?=\")',r11)
        #dz = re.findall(r'<div class=".*">(.*?)</div>', r11)
          if dz == []:
            with open(rz100, "a", encoding="utf-8") as file:
                file.write(f"{ptmc}-车牌：{chepai}=={r11}\n\n")
          else:
            dz = dz[0]
            sj = re.findall('(?<=EntranceTime" value=").*?(?=\")',r11)
            if sj == []:
                sj = "时间未知"
            else:
                sj = sj[0]
            je = re.findall('(?<=Amount" value=").*?(?=\")',r11)
            if je == []:
                je = "未知金额"
            else:
                je = je[0]
            text = f"平台：{ptmc}\n车牌：{chepai}\n地址：{dz}\n入场：{sj}\n金额：{je}\n\n"
            print(text)
            检测结果 = 发送检测(text, f"{ptmc}  {chepai}  {sj}")
            if 检测结果:
                print(检测结果)
            
    
        sj10 = (int(time.mktime(time.localtime(time.time()))))#时间戳
        sj13=random.randrange(100,333)#随礼3位数
        sj13 = f"{sj10}{sj13}"  #13位时间戳组合
######     钰管家停车        ######
        ptmc = "1417"
        url_ygjtc1 = f"https://cloud.zweiy.com/tianjs/services/api/zwei/roadgate/getFee?apiToken=1c5eab17-264c-4b92-a98d-6fb76189bfcc&originCode=wechat&lang=zh"
        headers_ygjtc1 = {
            "Host":"cloud.zweiy.com",
            "Connection":"keep-alive",
            
            "content-type":"application/json",
            "Accept-Encoding":"gzip,compress,br,deflate",
            "User-Agent":"Mozilla/5.0 (iPhone; CPU iPhone OS 18_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Mobile/15E148 MicroMessenger/8.0.49(0x18003112) NetType/WIFI Language/zh_CN",
            "Referer":"https://servicewechat.com/wxca5c50f0a67faada/23/page-frame.html"
        }
        data_ygjtc1 = {
            "carNo":chepai,
            "channeld":"",
            "parkingId":"",
            "payScene":""
        }
        try:
            r1 = requests.post(url=url_ygjtc1, headers=headers_ygjtc1, json=data_ygjtc1)
        #r1 = requests.get(url=url_ygjtc1, headers=headers_ygjtc1)
            r1.raise_for_status()
        except:
            print(f"\n请求异常：{chepai}  {ptmc} \n")
        else:
          r11 = r1.text
        #print(r11)
          dz = re.findall('(?<=parkingName\":\").*?(?=\")',r11)
          if dz == []:
            with open(rz100, "a", encoding="utf-8") as file:
                file.write(f"{ptmc}-车牌：{chepai}=={r11}\n\n")
          else:
            dz = dz[0]
            sj = re.findall('(?<=enterTime\":\").*?(?=\")',r11)
            if sj == []:
                sj = "时间未知"
            else:
                sj = sj[0]
            je = re.findall('(?<=totalAmt\":).*?(?=\,)',r11)
            if je == []:
                je = "未知金额"
            else:
                je = je[0]
            text = f"平台：{ptmc}\n车牌：{chepai}\n地址：{dz}\n入场：{sj}\n金额：{je}\n\n"
            print(text)
            检测结果 = 发送检测(text, f"{ptmc}  {chepai}  {sj}")
            if 检测结果:
                print(检测结果)
            
    
        sj10 = (int(time.mktime(time.localtime(time.time()))))#时间戳
        sj13=random.randrange(100,333)#随礼3位数
        sj13 = f"{sj10}{sj13}"  #13位时间戳组合
######       有位停车      ######
        ptmc = "1418"
        url_youweitc1 = f"https://cloud.ywpark.net/bbpark_new/cityService/getEnterOrdersByCarNo?carNo={chepai1}"
        headers_youweitc1 = {
            "Host":"cloud.ywpark.net",
            "Connection":"keep-alive",
            "content-type":"application/json",
            "Accept-Encoding":"gzip,compress,br,deflate",
            "User-Agent":"Mozilla/5.0 (iPhone; CPU iPhone OS 18_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Mobile/15E148 MicroMessenger/8.0.49(0x18003112) NetType/WIFI Language/zh_CN",
            "Referer":"https://servicewechat.com/wx601b524efeae2a66/73/page-frame.html"
        }
        #r1 = requests.post(url=url_youweitc1, headers=headers_youweitc1, json=data_youweitc1)
        try:
            r1 = requests.get(url=url_youweitc1, headers=headers_youweitc1)
            r1.raise_for_status()
        except:
            print(f"\n请求异常：{chepai}  {ptmc} \n")
        else:
          r11 = r1.text
        #print(r11)
          dz = re.findall('(?<=parkName\":\").*?(?=\")',r11)
          if dz == []:
            with open(rz100, "a", encoding="utf-8") as file:
                file.write(f"{ptmc}-车牌：{chepai}=={r11}\n\n")
          else:
            dz = dz[0]
            sj = re.findall('(?<=FEnterTime\":\").*?(?=\")',r11)
            if sj == []:
                sj = "时间未知"
            else:
                sj = sj[0]
            text = f"平台：{ptmc}\n车牌：{chepai}\n地址：{dz}\n入场：{sj}\n\n"
            print(text)
            检测结果 = 发送检测(text, f"{ptmc}  {chepai}  {sj}")
            if 检测结果:
                print(检测结果)
            
    
        sj10 = (int(time.mktime(time.localtime(time.time()))))#时间戳
        sj13=random.randrange(100,333)#随礼3位数
        sj13 = f"{sj10}{sj13}"  #13位时间戳组合
######      广东端州       ######
        ptmc = "1419"
        userId=f"0b2fe3{str(random.randrange(12345678,987654321))}244dc0{str(random.randrange(12345678,987654321))}ac5ac3a4"
        userId = list(userId)
        random.shuffle(userId)
        userId1 = ''.join(userId)
        userId = f"b25c{userId1[0:4]}-{userId1[5:9]}-{userId1[10:14]}-{userId1[14:18]}-{userId1[18:30]}"
        phone = "1" + str(["3","5","7","8","9"][random.randrange(0,4)]) + str(random.randrange(123456789,987654321))
        cpsl = len(chepai)#车牌数量长度
        if cpsl == 7:
            cpys = "blue"#蓝牌
        if cpsl == 8:
            cpys = "green"#绿牌
        uasj=random.randrange(0,585)#随机UA头
        ua = uatou[uasj].strip()
        url_端州1 = f"https://zqtc.parkingeasy.org.cn/micro-gateway/order/orderQueryC/inOrderSimple?carNum={chepai1}&carNumColor={cpys}&gmUserId=&scanSource=&entranceId=&companyId="
        headers_端州1 = {
            "Host":"zqtc.parkingeasy.org.cn",
            "Connection":"keep-alive",
            "Tenant-ld":"1",
            "Authorization":userId,
            "cmUserPhone":phone,
            "content-type":"application/json",
            "Accept-Encoding":"gzip,compress,br,deflate",
            "User-Agent":ua,
            "Referer":"https://servicewechat.com/wxed9f6bf36c1887e0/10/page-frame.html"
        }
        try:
            #r1 = requests.post(url=url_端州1, headers=headers_端州1, json=data_端州1)
            r1 = requests.get(url=url_端州1, headers=headers_端州1)
            r1.raise_for_status()
        except:
            print(f"\n请求异常：{chepai}  {ptmc}\n")
        else:
            r1 = r1.text
            dz = re.findall('(?<=parkName\":\").*?(?=\")',r1)
            if dz == []:
                with open(rz100, "a", encoding="utf-8") as file:
                    file.write(f"{ptmc}-车牌：{chepai}=={r1}\n\n")
            else:
                dz = dz[0]
                sj = re.findall('(?<=inTime\":\").*?(?=\")',r1)
                lk = re.findall('(?<=orderStatusName\":\").*?(?=\")',r1)
                tl = re.findall('(?<=parkTime\":\").*?(?=\")',r1)
                xz = re.findall('(?<=orderTypeName\":\").*?(?=\")',r1)
                bd = re.findall('(?<=cmUserPhone\":\").*?(?=\")',r1)
                if sj != []:
                    sj=sj[0]
                if lk != []:
                    lk =lk[0]
                if tl != []:
                    tl = tl[0]
                if xz != []:
                    xz = xz[0]
                if bd != []:
                    bd = bd[0]
                text = f"平台：{ptmc}--{lk}\n车牌：{chepai}\n地址：{dz}\n入场：{sj}\n停留：{tl}\n绑定：{bd}\n性质：{xz}\n\n"
                print(text)
                检测结果 = 发送检测(text, f"{ptmc}  {chepai}  {sj}")
                if 检测结果:
                    print(检测结果)
                
            
        uasj=random.randrange(0,585)#随机UA头
        ua = uatou[uasj].strip()
        url_端州2 = f"https://zqtc.parkingeasy.org.cn/micro-gateway/order/orderQueryC/orderInfoPage"
        headers_端州2 = {
            "Host":"zqtc.parkingeasy.org.cn",
            "Connection":"keep-alive",
            
            "Tenant-ld":"1",
            "Authorization":userId,
            "cmUserPhone":phone,
            "content-type":"application/json",
            "Accept-Encoding":"gzip,compress,br,deflate",
            "User-Agent":ua,
            "Referer":"https://servicewechat.com/wxed9f6bf36c1887e0/10/page-frame.html"
        }
        data_端州2 = {
            "companyId":"",
            "carNum":chepai,
            "carNumColor":cpys,
            "currentPage":1,
            "pageSize":10,
            "orderSelectType":"wait",
            "filterOrderIds":[]
        }
        try:
            r2 = requests.post(url=url_端州2, headers=headers_端州2, json=data_端州2)
            #r2 = requests.get(url=url_端州2, headers=headers_端州2)
            r2.raise_for_status()
        except:
            print(f"\n请求异常：{chepai}  {ptmc}\n")
        else:
            r2 = r2.text
            orderId = re.findall('(?<=orderId\":\").*?(?=\")',r2)
            sj1 = re.findall('(?<=inTime\":\").*?(?=\")',r2)
            lk1 = re.findall('(?<=outTime\":\").*?(?=\")',r2)
            tl1 = re.findall('(?<=parkTime\":\").*?(?=\")',r2)
            if orderId == []:
                with open(rz100, "a", encoding="utf-8") as file:
                    file.write(f"{ptmc}-车牌：{chepai}=={r2}\n\n")
            else:
                dzsl = 0
                qbsl = ""
                for i in range(len(lk1)):
                    sj = sj1[dzsl]
                    lk = lk1[dzsl]
                    tl = tl1[dzsl]
                    qbsl = f"\n入场：{sj}\n离开：{lk}\n停留：{tl}\n{qbsl}"
                    dzsl = dzsl + 1
                orderId = orderId[0]
                sj = sj1[0]
                lk = lk1[0]
                tl = tl1[0]
                uasj=random.randrange(0,585)#随机UA头
                ua = uatou[uasj].strip()
                url_端州22 = f"https://zqtc.parkingeasy.org.cn/micro-gateway/order/orderQueryC/orderInfo?orderId={orderId}"
                headers_端州22 = {
                    "Host":"zqtc.parkingeasy.org.cn",
                    "Connection":"keep-alive",
                    "Tenant-ld":"1",
                    "Authorization":userId,
                    "cmUserPhone":phone,
                    "content-type":"application/json",
                    "Accept-Encoding":"gzip,compress,br,deflate",
                    "User-Agent":ua,
                    "Referer":"https://servicewechat.com/wxed9f6bf36c1887e0/10/page-frame.html"
                }
                try:
                    #r22 = requests.post(url=url_端州22, headers=headers_端州22, json=data_端州22)
                    r22 = requests.get(url=url_端州22, headers=headers_端州22)
                    r22.raise_for_status()
                except:
                    print(f"\n请求异常：{chepai}  {ptmc}\n")
                else:
                    r22 = r22.text
                    dz = re.findall('(?<=parkName\":\").*?(?=\")',r22)
                    if dz != []:
                        dz = dz[0]
                    bd = re.findall('(?<=cmUserPhone\":\").*?(?=\")',r22)
                    if bd != []:
                        bd = bd[0]
                    text = f"平台：{ptmc}-历史记录\n车牌：{chepai}\n地址：{dz}\n入场：{sj}\n停留：{tl}\n绑定：{bd}\n\n全部记录：{qbsl}\n"
                    print(text)
                    检测结果 = 发送检测(text, f"{ptmc}  {chepai}  {sj}")
                    if 检测结果:
                        print(检测结果)
                    
                   
        
    
        sj10 = (int(time.mktime(time.localtime(time.time()))))#时间戳
        sj13=random.randrange(100,333)#随礼3位数
        sj13 = f"{sj10}{sj13}"  #13位时间戳组合

######     容桂停车        ######
        ptmc = "1420"
        url_rongguitc1 = f"https://v2.rgparking.cn/w/Order/ParkOrder/QueryToBePayOrderByVehicleInfo.do"
        headers_rongguitc1 = {
            "Host":"v2.rgparking.cn",
            "Connection":"keep-alive",
            
            "Accept":"application/json",
            "zb-s-u":"",
            "content-type":"application/json",
            "zb-s":"",
            "zb-pt":"",
            "zb-p":rongguitcyzm,
            "X-User-Agent":"wx_mini_app",
            "zb-u":"",
            "Accept-Encoding":"gzip,compress,br,deflate",
            "User-Agent":"Mozilla/5.0 (iPhone; CPU iPhone OS 18_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Mobile/15E148 MicroMessenger/8.0.49(0x18003112) NetType/4G Language/zh_CN",
            "Referer":"https://servicewechat.com/wx6138ffbe3e542521/98/page-frame.html"
        }
        data_rongguitc1 = {
            "vehicleType":"2",
            "plateNumber":chepai,
            "orderId":"",
            "pageSize":200,
            "page":1,
            "orderType":"ASC"
        }
        try:
            r1 = requests.post(url=url_rongguitc1, headers=headers_rongguitc1, json=data_rongguitc1)
        #r1 = requests.get(url=url_rongguitc1, headers=headers_rongguitc1)
            r1.raise_for_status()
        except:
            print(f"\n请求异常：{chepai}  {ptmc} \n")
        else:
          r11 = r1.text
        #print(r11)
          dz = re.findall('(?<=parkName\":\").*?(?=\")',r11)
          if dz == []:
            with open(rz100, "a", encoding="utf-8") as file:
                file.write(f"{ptmc}-车牌：{chepai}=={r11}\n\n")
          else:
            dz = dz[-1]
            sj = re.findall('(?<=parkingTime\":).*?(?=\,)',r11)
            if sj == []:
                sj = "时间未知"
            else:
                sj = sj[-1]#获取时间戳  转换日期
                sj = sj[0:10]#十位时间戳
                sj = int(sj)#转化数字
                sj = datetime.datetime.fromtimestamp(sj)#转换日期
            tl = re.findall('(?<=parkDurationMin\":\").*?(?=\")',r11)
            if tl == []:
                tl = "时间未知"
            else:
                tl = tl[-1]
            text = f"平台：{ptmc}\n车牌：{chepai}\n地址：佛山市容桂{dz}\n入场：{sj}\n停留：{tl}\n\n"
            print(text)
            检测结果 = 发送检测(text, f"{ptmc}  {chepai}  {sj}")
            if 检测结果:
                print(检测结果)
            
    
        sj10 = (int(time.mktime(time.localtime(time.time()))))
        sj13=random.randrange(100,333)
        sj13 = f"{sj10}{sj13}"  #13位时间戳 
        
        
######       佛山安云      ######
        ptmc = "1421"
        chepai2 = f"{chepai1[0:9].lower()}{chepai1[9:]}"
        url_fsanyun1 = f"http://wx.gateway.cxyun.net.cn/ParkingPayment/CalculateParkingFee?licensePlate={chepai1}&parkingId="
        headers_fsanyun1 = {
            "Host":"wx.gateway.cxyun.net.cn",
            "Cookie":f"SERVERID=a34d644472ad3db38df2e118f518f283|1728148216|1728148200; SmartSystem_WeiXinUser_DefaultPlate={chepai2}; ASP.NET_SessionId=kg15jzd3q3pvqtwgqszwaf14; SmartSystem_WeiXinOpenId=omaLE5xTYgmzVrxwJLcbDZu_bvtU; SmartSystem_WeiXinUser_Request_CompnayId=1302155846122311681",
            "Connection":"keep-alive",
            "Upgrade-Insecure-Requests":"1",
            "Accept":"text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
            "User-Agent":"Mozilla/5.0 (iPhone; CPU iPhone OS 18_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Mobile/15E148 MicroMessenger/8.0.49(0x18003112) NetType/WIFI Language/zh_CN",
            "Referer":"http://wx.gateway.cxyun.net.cn/ParkingPayment/LicensePlatePayment",
            "Accept-Language":"zh-CN,zh-Hans;q=0.9",
            "Accept-Encoding":"gzip, deflate"
        }
        #r1 = requests.post(url=url_fsanyun1, headers=headers_fsanyun1, json=data_fsanyun1)
        try:
            r1 = requests.get(url=url_fsanyun1, headers=headers_fsanyun1)
            r1.raise_for_status()
        except:
            print(f"\n请求异常：{chepai}  {ptmc} \n")
        else:
          r11 = r1.text
        #print(r11)
          dz = re.findall('(?<=PKName" value=").*?(?=\")',r11)
          if dz == []:
            with open(rz100, "a", encoding="utf-8") as file:
                file.write(f"{ptmc}-车牌：{chepai}=={r11}\n\n")
          else:
            dz = dz[0]
            sj = re.findall('(?<=EntranceTime" value=").*?(?=\")',r11)
            if sj == []:
                sj = "时间未知"
            else:
                sj = sj[0]
            je = re.findall('(?<=Amount" value=").*?(?=\")',r11)
            if je == []:
                je = "未知金额"
            else:
                je = je[0]
            text = f"平台：{ptmc}\n车牌：{chepai}\n地址：{dz}\n入场：{sj}\n金额：{je}\n\n"#"
            print(text)
            检测结果 = 发送检测(text, f"{ptmc}  {chepai}  {sj}")
            if 检测结果:
                print(检测结果)
            
            
        sj10 = (int(time.mktime(time.localtime(time.time())))) * 1000
        sj13=random.randrange(100,333)
        sj13 = f"{sj10}{sj13}"  #13位时间戳
        #huzhuyzm = "cfe6b251-50a6-41c3-976c-8cd206812d2c"
######    广东互助         ######
        ptmc = "广东互助"
        url_huzhutc1 = f"https://api-cloud.kapark.cn/api/parking/getParkingFee?access_token={huzhuyzm}&parkId=-1&plate={chepai1}"
        headers_huzhutc1 = {
            "Host":"api-cloud.kapark.cn",
            "Connection":"keep-alive",
            "content-type":"application/json;charset=utf-8",
            "Accept-Encoding":"gzip,compress,br,deflate",
            "User-Agent":"Mozilla/5.0 (iPhone; CPU iPhone OS 18_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Mobile/15E148 MicroMessenger/8.0.49(0x18003112) NetType/WIFI Language/zh_CN",
            "Referer":"https://servicewechat.com/wxd5b634eee634be03/95/page-frame.html"
        }
        try:
            #r1 = requests.post(url=url_huzhutc1, headers=headers_huzhutc1, json=data_huzhutc1)
            r1 = requests.get(url=url_huzhutc1, headers=headers_huzhutc1)
            r1.raise_for_status()
        except:
            print(f"\n1请求异常：{chepai}  {ptmc}\n")
        else:
            r11 = r1.text
            #print(r11)
            err_message = re.findall('(?<=err_message\":\").*?(?=\")',r11)
            if err_message != []:
                err_message = err_message[0]
                #print("err_message",err_message)
                if err_message == "请重新登陆":
                    url_huzhutc3 = f"https://api-cloud.kapark.cn/auth/oauth/token"
                    headers_huzhutc3 = {
                        "Host":"api-cloud.kapark.cn",
                        "Connection":"keep-alive",
                        
                        "content-type":"application/x-www-form-urlencoded;charset=UTF-8",
                        "Accept-Encoding":"gzip,compress,br,deflate",
                        "User-Agent":"Mozilla/5.0 (iPhone; CPU iPhone OS 18_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Mobile/15E148 MicroMessenger/8.0.49(0x18003112) NetType/WIFI Language/zh_CN",
                        "Referer":"https://servicewechat.com/wxd5b634eee634be03/95/page-frame.html"
                    }
                    data_huzhutc3 = f"username=unosX0Rs_0YcTRV3Vt&password=b5b28410ffb4aa0e8f913c22d38daaff&grant_type=password&scope=app&client_id=kp&client_secret=Parking2018"
 
                    try:
                        r3 = requests.post(url=url_huzhutc3, headers=headers_huzhutc3, data=data_huzhutc3)
                        #r3 = requests.get(url=url_huzhutc3, headers=headers_huzhutc3)
                        r3.raise_for_status()
                    except:
                        print(f"\n3请求异常：{chepai}  {ptmc}\n")
                    else:
                        r33 = r3.text
                        #print(r33)
                        huzhuyzm = re.findall('(?<=access_token\":\").*?(?=\")',r33)
                        if huzhuyzm != []:
                            huzhuyzm = huzhuyzm[0]
                            #print(huzhuyzm)
                            url_huzhutc1 = f"https://api-cloud.kapark.cn/api/parking/getParkingFee?access_token={huzhuyzm}&parkId=-1&plate={chepai1}"
                            headers_huzhutc1 = {
                                "Host":"api-cloud.kapark.cn",
                                "Connection":"keep-alive",
                                "content-type":"application/json;charset=utf-8",
                                "Accept-Encoding":"gzip,compress,br,deflate",
                                "User-Agent":"Mozilla/5.0 (iPhone; CPU iPhone OS 18_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Mobile/15E148 MicroMessenger/8.0.49(0x18003112) NetType/WIFI Language/zh_CN",
                                "Referer":"https://servicewechat.com/wxd5b634eee634be03/95/page-frame.html"
                            }
                            try:
                                #r1 = requests.post(url=url_huzhutc1, headers=headers_huzhutc1, json=data_huzhutc1)
                                r1 = requests.get(url=url_huzhutc1, headers=headers_huzhutc1)
                                r1.raise_for_status()
                            except:
                                print(f"\n请求异常：{chepai}  {ptmc}\n")
                            else:
                                r11 = r1.text
                                #print(r11)
            dz = re.findall('(?<=parkName\":\").*?(?=\")',r11)
            if dz == []:
                with open(rz100, "a", encoding="utf-8") as file:
                    file.write(f"{ptmc}-车牌：{chepai}=={r11}\n\n")
            else:
                dz = dz[0]
                sj = re.findall('(?<=enterDateTime\":\").*?(?=\")',r11)
                if sj == []:
                    sj = "未知"
                else:
                    sj = sj[0]
                text = f"平台：{ptmc}\n车牌：{chepai}\n地址：{dz}\n入场：{sj}\n\n"#"
                print(text)
                检测结果 = 发送检测(text, f"{ptmc}  {chepai}  {sj}")
                if 检测结果:
                    print(检测结果)
######      广东河源停车       ######
        sj13 = (int(time.mktime(time.localtime(time.time())))) * 1000
        ptmc = "1423"
        编码字符 = "NXJEIZ0Q1VZXLO5VGIISK9TV49VTISDYNXJEIZ0Q1VZXLO5VGIISK9TV49VTISDYNXJEIZ0Q1VZXLO5VGIISK9TV49VTISDYNXJEIZ0Q1VZXLO5VGIISK9TV49VTISDYNXJEIZ0Q1VZXLO5VGIISK9TV49VTISDYNXJEIZ0Q1VZXLO5VGIISK9TV49VTISDYNXJEIZ0Q1VZXLO5VGIISK9TV49VTISDY"
        编码 = ""
        for i in range(32):
            编码 = f"{编码}{编码字符[random.randrange(0,len(编码字符))].strip()}"
        编码 = ('{"driverDealerId":0,' + f'"ts":{sj13},"authModel":1,"buyid":"","ns":"{编码}","openid":"oDIrM6TcwKZ_1DjtPiUGOfqod_ZA"' + '}').encode('utf-8')
        编码 = base64.b64encode(编码).decode()
        url_河源停车 = f"https://public.heyuanparking.com/api/charge/v2/api/parkOrders/msp/plateNo?plateNo={chepai1}&plateColor=&dealerId=0&isHK=0"
        headers_河源停车 = {
            "Host":"public.heyuanparking.com",
            "Authorization":"",
            "Sec-Fetch-Site":"same-origin",
            "Accept-Language":"zh-CN,zh-Hans;q=0.9",
            "Accept-Encoding":"gzip, deflate, br",
            "Sec-Fetch-Mode":"cors",
            "Accept":"application/json, text/plain, */*",
            "ClientType":"2",
            "User-Agent":uatou[random.randrange(0,585)].strip(),
            "Referer":"https://public.heyuanparking.com/",
            "CustomPayload":编码,
            "Connection":"keep-alive",
            "Sec-Fetch-Dest":"empty"
        }
        try:
            #r = requests.post(url=url_河源停车, headers=headers_河源停车, json=data_河源停车)
            r = requests.get(url=url_河源停车, headers=headers_河源停车)
            r.raise_for_status()
        except:
            print(f"\n请求异常：河源停车{chepai}  {ptmc}\n")
        else:
            r = r.text
            #print(f"河源停车\n{r}")
            dz = re.findall('(?<=parkId\":).*?(?=,)',r)
            if r == '{"code":"200","msg":"SUCCESS","data":{"count":0,"parkId":null,"uniqueId":null,"arrearsOnly":0}}':
                with open(rz100, "a", encoding="utf-8") as file:
                    file.write(f"{ptmc}-车牌：{chepai}=={r}\n\n")
            else:
                dz1 = re.findall('(?<=uniqueId\":\").*?(?=\")',r)
                地址 = dz[0] if dz != [] else "未知"
                地址1 = dz1[0] if dz1 != [] else "未知"
                url_河源停车 = f"https://public.heyuanparking.com/api/charge/v2/api/parkOrders/msp/detail"
                headers_河源停车 = {
                    "Host":"public.heyuanparking.com",
                    "Accept":"application/json, text/plain, */*",
                    "Authorization":"",
                    "Sec-Fetch-Site":"same-origin",
                    "Accept-Language":"zh-CN,zh-Hans;q=0.9",
                    "Accept-Encoding":"gzip, deflate, br",
                    "Sec-Fetch-Mode":"cors",
                    "Content-Type":"application/json",
                    "Origin":"https://public.heyuanparking.com",
                    "ClientType":"2",
                    "User-Agent":uatou[random.randrange(0,585)].strip(),
                    "Referer":"https://public.heyuanparking.com/",
                    "CustomPayload":编码,
                    
                    "Sec-Fetch-Dest":"empty",
                    "Connection":"keep-alive"
                }
                data_河源停车 = {
                    "uniqueId":地址1,
                    "parkId":地址,
                    "dealerId":"0",
                    "couponCodes":[],
                    "isUseCoupon":1
                }
                try:
                    r = requests.post(url=url_河源停车, headers=headers_河源停车, json=data_河源停车)
                    #r = requests.get(url=url_河源停车, headers=headers_河源停车)
                    r.raise_for_status()
                except:
                    print(f"\n请求异常：河源停车{chepai}  {ptmc}\n")
                else:
                    r = r.text
                    #print(f"河源停车\n{r}")
                dz = re.findall('(?<=parkAddr\":\").*?(?=\")',r)
                dz1 = re.findall('(?<=parkName\":\").*?(?=\")',r)
                sj = re.findall('(?<=parkStartTime\":\").*?(?=\")',r)
                lk = re.findall('(?<=servicePhone\":\").*?(?=\")',r)
                sjh = re.findall('(?<=parkTimeText\":\").*?(?=\")',r)
                地址 = dz[0] if dz != [] else "未知"
                地址1 = dz1[0] if dz1 != [] else "未知"
                时间 = sj[0] if sj != [] else "未知"
                手机号 = sjh[0] if sjh != [] else "未知"
                text = f"平台：{ptmc}\n车牌：{chepai}\n地址：广东省河源市{地址}\n地址：广东省河源市{地址1}\n入场：{时间}\n手机号：{手机号}\n\n"
                print(text)
                检测结果 = 发送检测(text, f"{ptmc}  {chepai}  {时间}")
                if 检测结果:
                    print(检测结果)
######     广东智云        ######
        ptmc = "1424"
        url_广东智云 = f"https://park.agving.com/parking-park-ms/parkRecord/applet/current-plate-park"
        headers_广东智云 = {
            "Host":"park.agving.com",
            "Accept":"application/json, text/plain, */*",
            "Sec-Fetch-Site":"same-origin",
            "Accept-Language":"zh-CN,zh-Hans;q=0.9",
            "Accept-Encoding":"gzip, deflate, br",
            "Sec-Fetch-Mode":"cors",
            "Content-Type":"application/json",
            "Origin":"https://park.agving.com",
            "User-Agent":uatou[random.randrange(0,585)].strip(),
            "Referer":"https://park.agving.com/h5/wxpublic/index.html",
            
            "Connection":"keep-alive",
            "Sec-Fetch-Dest":"empty"
        }
        data_广东智云 = {
            "plateNo":chepai,
            "wxPublicOpenId":"",
            "zfbUserId":"",
            "wxAppletOpenId":""
        }
        try:
            r = requests.post(url=url_广东智云, headers=headers_广东智云, json=data_广东智云)
            #r = requests.get(url=url_广东智云, headers=headers_广东智云)
            r.raise_for_status()
        except:
            print(f"\n请求异常：广东智云")#{chepai}  {ptmc}\n")
        else:
            r = r.text
            #print(f"广东智云\n{r}")
            with open(rz100, "a", encoding="utf-8") as file:
                file.write(f"{ptmc}-车牌：{chepai}=={r}\n\n")
            dz = re.findall('(?<=parkingName\":\").*?(?=\")',r)
            if dz != []:
                sj = re.findall('(?<=inTime\":\").*?(?=\")',r)
                lk = re.findall('(?<=parkingAddress\":\").*?(?=\")',r)
                地址 = dz[0] if dz != [] else "未知"
                时间 = sj[0] if sj != [] else "未知"
                离开 = lk[0] if lk != [] else "未知"
                text = f"平台：{ptmc}\n车牌：{chepai}\n地址：{地址}\n地址：{离开}\n入场：{时间}\n\n"
                print(text)
                检测结果 = 发送检测(text, f"{ptmc}  {chepai}  {时间}")
                if 检测结果:
                    print(检测结果)
                    
######       广东新乐泊1425      ######
        ptmc = "1425"
        url_广东新乐泊停车 = f"https://pay.nptpark.com/converge/mvcapi/v1/h5/netpay/queryFee"
        headers_广东新乐泊停车 = {
            "Host":"pay.nptpark.com",
            "Accept":"*/*",
            "Sec-Fetch-Site":"same-origin",
            "Accept-Language":"zh-CN,zh-Hans;q=0.9",
            "Accept-Encoding":"gzip, deflate, br",
            "Sec-Fetch-Mode":"cors",
            #"token":"eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJ0b2tlbiI6ImVUcmdPa1RyOWNVdVFiUWkifQ.JcPnKRkvhHaGrTUI0TyXGlkltOZzV6BQkcRl8dVJOWI",
            "Origin":"https://pay.nptpark.com",
            
            "User-Agent":uatou[random.randrange(0,585)].strip(),
            "Referer":"https://pay.nptpark.com/h5/",
            "Connection":"keep-alive",
            "Content-Type":"application/json",
            "Sec-Fetch-Dest":"empty"
        }
        data_广东新乐泊停车 = {
            "plateNo":chepai,
            "empId":"",
            "deviceCode":"",
            "paySourceType":8,
            "appId":"wxf455b19ba9af3414",
            "platformCode":"9027724343",
            "traceId":""
        }
        try:
            r = requests.post(url=url_广东新乐泊停车, headers=headers_广东新乐泊停车, json=data_广东新乐泊停车)
            #r = requests.get(url=url_广东新乐泊停车, headers=headers_广东新乐泊停车)
            r.raise_for_status()
        except:
            print(f"\n请求异常：广东新乐泊停车")#{chepai}  {ptmc}\n")
        else:
            r = r.text
            #print(f"广东新乐泊停车\n{r}")
            with open(rz100, "a", encoding="utf-8") as file:
                file.write(f"{ptmc}-车牌：{chepai}=={r}\n\n")
            dz = re.findall('(?<=pname\":\").*?(?=\")',r)
            if dz != []:
                sj = re.findall('(?<=itime\":).*?(?=,)',r)
                tl = re.findall('(?<=ctime\":).*?(?=,)',r)
                地址 = dz[0] if dz != [] else "未知"
                时间 = datetime.datetime.fromtimestamp(int(sj[0][0:10])) if sj != [] else "未知"
                停留 = int(tl[0]) - int(sj[0]) if tl != [] and sj != [] else "未知"
                # 秒数  转换?天?小时?分钟?秒
                分, 秒 = divmod(停留, 60)#变量秒数,秒数
                时, 分 = divmod(分, 60)#转换分钟数
                天, 时 = divmod(时, 24)#转换天数+小时
                停留 = f"{天}天{时}时{分}分{秒}秒"
                text = f"平台：{ptmc}\n车牌：{chepai}\n地址：{地址}\n入场：{时间}\n停留：{停留}\n\n"
                print(text)
                检测结果 = 发送检测(text, f"{ptmc}  {chepai}  {时间}")
                if 检测结果:
                    print(检测结果)
                    
######       广东全众云1425      ######
        ptmc = "1426"
        url = f'https://p.zh28.com/http/CarVip/searchCar?car_num={chepai1}&user_id=1369610'
        headers={
            'Host': 'p.zh28.com',
            'Connection': 'keep-alive',
            'content-type': 'application/json',
            'Accept-Encoding': 'gzip,compress,br,deflate',
            'User-Agent': uatou[random.randrange(0,585)].strip(),
            'Referer': 'https://servicewechat.com/wx638ac90fbfe79b79/49/page-frame.html',
        }
        try:
            data = requests.get(url=url, headers=headers)
            #r1 = requests.get(url=url_hxactc1, headers=headers_hxactc1)
            data.raise_for_status()
        except:
            print(f"\n请求异常：{chepai}  {ptmc} \n")
        else:
            data = data.text
            if "name" not in data:
                with open(rz100, "a", encoding="utf-8") as file:
                  file.write(f"{ptmc}-车牌：{chepai}=={data}\n\n")
            else:
                
                inTime = re.findall(r'"create_time"\s*:\s*"([^"]+)"', data)
                parkName = re.findall(r'"name"\s*:\s*"([^"]+)"', data)
                stopTime = re.findall(r'"address"\s*:\s*"([^"]+)"', data)
                beizhu = re.findall(r'"car_owner_mobile"\s*:\s*"([^"]+)"', data)
                
                inTime = inTime[0] if inTime else "未知时间"
                parkName = parkName[0] if parkName else "未知车场"
                stopTime = stopTime[-1] if stopTime else "未知停留"
                beizhu = beizhu[0] if beizhu else "未知备注"
                data = re.findall(r'"\s*:\s*"([^"]+)"', data)
                text = f"平台：{ptmc}\n车牌：{chepai}\n地址：{parkName}\n入场：{inTime}\n停留：{stopTime}\n备注：{beizhu}\n\n"
                print(text)
                检测结果 = 发送检测(text, f"{ptmc}  {chepai}  {inTime}")
                if 检测结果:
                    print(检测结果)
    print(f"第14 广东1-26-第{xhcs}遍运行结束,等待{xhjg}秒继续")
    time.sleep(xhjg)
  print(f"第14 广东1-26结束")

def xc15():
  
  xhcs = 0   #循环次数
  xhjg = xhjg1 * 60#设置分钟数
  for i in range(xhzs):  #循环次数设置
    xhcs = xhcs + 1
    for chepai in 列表车牌:
        chepai1 = urllib.parse.quote(chepai)
        #a=random.randrange(1,3)
        #time.sleep(a)#强制等待
        with open(TZrz0, "r", encoding="utf-8") as tzrz:
            tzrz = tzrz.readlines()[-1].strip()
            if tzrz == "停止":
                sys.exit()#停止运行
            while tzrz == "暂停":
                time.sleep(60)
                with open(TZrz0, "r", encoding="utf-8") as tzrz:
                    tzrz = tzrz.readlines()[-1].strip()
        sj = (int(time.mktime(time.localtime(time.time()))))
        sj13=random.randrange(100,333)
        sj = f"{sj}{sj13}"  #13位时间戳
        #print("时间戳====",sj)
        """
#####         百盛云           #####    
        ptmc = "1501"
        url_baishengyun = f"https://bisenpark.com/car/carpresence/getByCarNumber"
        headers_baishengyun = {
          "Host":"bisenpark.com",
          "Connection":"keep-alive",
          
          "content-type":"application/json",
          "Accept-Encoding":"gzip,compress,br,deflate",
          "User-Agent":"Mozilla/5.0 (iPhone; CPU iPhone OS 17_3 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Mobile/15E148 MicroMessenger/8.0.49(0x18003137) NetType/WIFI Language/zh_CN"
        }
        data_baishengyun = {
          "carNumber":chepai
        }
        try:
            r1 = requests.post(url=url_baishengyun, headers=headers_baishengyun, json=data_baishengyun)
            r1.raise_for_status()
        except:
            print(f"\n请求异常：{chepai}  {ptmc} \n")
        else:
          r11 = r1.text
          #print(r11)
          dz = re.findall('(?<=parkName\":\").*?(?=\")',r11)
          sj = re.findall('(?<=inTime\":\").*?(?=\")',r11)
          rk = re.findall('(?<=inChannel\":\").*?(?=\")',r11)
          zp = re.findall('(?<=inImg\":\").*?(?=\")',r11)
          if dz == []:
              with open(rz100, "a", encoding="utf-8") as file:
                  file.write(f"百盛云-车牌：{chepai}{r11}\n\n")
          else:
            dz = dz[0]
            if sj == []:
                sj ="时间未知"
            else:
                sj = sj[0]
            if rk == []:
                print
            else:
                rk = rk[0]
            if zp ==[]:
                print
            else:
                zp = zp[0]
            
            text = f"平台：{ptmc}\n车牌：{chepai}\n地址：{dz}==>{rk}\n入场：{sj}\n照片：{zp}\n\n"
            print(text)
            检测结果 = 发送检测(text, f"{ptmc}  {chepai}  {sj}")
            if 检测结果:
                print(检测结果)
        """
    
        sj10 = (int(time.mktime(time.localtime(time.time()))))#时间戳
        sj13=random.randrange(100,333)#随礼3位数
        sj13 = f"{sj10}{sj13}"  #13位时间戳组合
######      株洲停车       ######
        ptmc = "1502"
        url_zztc1 = f"https://public.zzchuxing.com/api/charge/v2/api/parkOrders/msp/plateNo?plateNo={chepai1}&plateColor=&dealerId=0"
        headers_zztc1 = {
            "Host":"public.zzchuxing.com",
            "Authorization":"",
            "Sec-Fetch-Site":"same-origin",
            "Accept-Language":"zh-CN,zh-Hans;q=0.9",
            "Accept-Encoding":"gzip, deflate, br",
            "Sec-Fetch-Mode":"cors",
            "Accept":"application/json, text/plain, */*",
            "ClientType":"2",
            "User-Agent":"Mozilla/5.0 (iPhone; CPU iPhone OS 18_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Mobile/15E148 MicroMessenger/8.0.49(0x18003112) NetType/WIFI Language/zh_CN",
            "Referer":"https://public.zzchuxing.com/",
            "CustomPayload":zztcyzm,
            "Connection":"keep-alive",
            "Sec-Fetch-Dest":"empty"
        }
        #r1 = requests.post(url=url_zztc1, headers=headers_zztc1, json=data_zztc1)
        try:
            r1 = requests.get(url=url_zztc1, headers=headers_zztc1)
            r1.raise_for_status()
        except:
            print(f"\n请求异常：{chepai}  {ptmc} \n")
        else:
          r11 = r1.text
          #print(r11)
          dz = re.findall('(?<=parkId\":).*?(?=\,)',r11)
          dz = dz[0] if dz != [] else "null"
          if dz == "null":
              with open(rz100, "a", encoding="utf-8") as file:
                  file.write(f"{ptmc}-车牌：{chepai}=={r11}\n\n")
          else:
            dz1 = re.findall('(?<=uniqueId\":\").*?(?=\")',r11)
            if dz1 == []:
                dz1 = "20220111165902630908347349929923"
            else:
                dz1 = dz1[0]
            url_zztc2 = f"https://public.zzchuxing.com/api/charge/v2/api/parkOrders/msp/detail"
            headers_zztc2 = {
                "Host":"public.zzchuxing.com",
                "Accept":"application/json, text/plain, */*",
                "Authorization":"",
                "Sec-Fetch-Site":"same-origin",
                "Accept-Language":"zh-CN,zh-Hans;q=0.9",
                "Accept-Encoding":"gzip, deflate, br",
                "Sec-Fetch-Mode":"cors",
                "Content-Type":"application/json",
                "Origin":"https://public.zzchuxing.com",
                "ClientType":"2",
                "User-Agent":"Mozilla/5.0 (iPhone; CPU iPhone OS 18_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Mobile/15E148 MicroMessenger/8.0.49(0x18003112) NetType/WIFI Language/zh_CN",
                "Referer":"https://public.zzchuxing.com/",
                "CustomPayload":zztcyzm,
                
                "Sec-Fetch-Dest":"empty",
                "Connection":"keep-alive"
            }
            data_zztc2 = {
                "uniqueId":dz1,
                "parkId":dz,
                "dealerId":"0",
                "couponCodes":[],
                "isUseCoupon":1
            }
            try:
                r2 = requests.post(url=url_zztc2, headers=headers_zztc2, json=data_zztc2)
                #r2 = requests.get(url=url_zztc2, headers=headers_zztc2)
                r2.raise_for_status()
            except:
                print(f"\n请求异常：{chepai}  {ptmc}\n")
            else:
              r22 = r2.text
              dz = re.findall('(?<=parkAddr\":\").*?(?=\")',r22)
              if dz == []:
                dz = "未知"
              else:
                dz = dz[0]
              sj = re.findall('(?<=parkStartTime\":\").*?(?=\")',r22)
              if sj == []:
                  sj = "时间未知"
              else:
                  sj = sj[0]
              tl = re.findall('(?<=parkTimeText\":\").*?(?=\")',r22)
              je = re.findall('(?<=parkEndTime\":\").*?(?=\")',r22)
              if tl == []:
                  tl = "时间未知"
              else:
                  tl = tl[0]
              if je == []:
                  je = "未知金额"
              else:
                  je = je[0]
              text = f"平台：{ptmc}\n车牌：{chepai}\n地址：{dz}\n入场：{sj}\n停留：{tl}\n离开：{je}\n\n"
              print(text)
              检测结果 = 发送检测(text, f"{ptmc}  {chepai}  {sj}")
              if 检测结果:
                  print(检测结果)
              
    
        sj10 = (int(time.mktime(time.localtime(time.time()))))#时间戳
        sj13=random.randrange(100,333)#随礼3位数
        sj13 = f"{sj10}{sj13}"  #13位时间戳组合
######       武汉停哪      ######
        ptmc = "1503"
        cpsl = len(chepai)#车牌数量长度
        if cpsl == 7:
            cpys = 1#蓝牌
        if cpsl == 8:
            cpys = 6#绿牌
        url_wuhantn1 = f"https://smart.tnar.cn/msf_fee/fee/calFee"
        headers_wuhantn1 = {
            "Host":"smart.tnar.cn",
            "Connection":"keep-alive",
            
            "content-type":"application/json",
            "Accept-Encoding":"gzip,compress,br,deflate",
            "User-Agent":"Mozilla/5.0 (iPhone; CPU iPhone OS 18_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Mobile/15E148 MicroMessenger/8.0.49(0x18003112) NetType/WIFI Language/zh_CN",
            "Referer":"https://servicewechat.com/wx080393b1d9c64795/98/page-frame.html"
        }
        data_wuhantn1 = {
            "carId":chepai,
            "carType":cpys
        }
        try:
            r1 = requests.post(url=url_wuhantn1, headers=headers_wuhantn1, json=data_wuhantn1)
            #r1 = requests.get(url=url_wuhantn1, headers=headers_wuhantn1)
            r1.raise_for_status()
        except:
            print(f"\n请求异常：{chepai}  {ptmc} \n")
        else:
          r11 = r1.text
          #print(r11)
          dz = re.findall('(?<=parkName\":\").*?(?=\")',r11)
          if dz == []:
              with open(rz100, "a", encoding="utf-8") as file:
                  file.write(f"{ptmc}-车牌：{chepai}=={r11}\n\n")
          else:
            dz = dz[0]
            sj = re.findall('(?<=inTime\":\").*?(?=\")',r11)
            if sj == []:
                sj = "时间未知"
            else:
                sj = sj[0]
            tl = re.findall('(?<=parkTimeStr\":\").*?(?=\")',r11)
            if tl == []:
                tl = "时间未知"
            else:
                tl = tl[0]
            je = re.findall('(?<=inPhoto\":\").*?(?=\")',r11)
            if je == []:
                je = "未知金额"
            else:
                je = je[0]
            text = f"平台：{ptmc}\n车牌：{chepai}\n地址：{dz}\n入场：{sj}\n停留：{tl}\n照片：{je}\n\n"
            print(text)
            检测结果 = 发送检测(text, f"{ptmc}  {chepai}  {sj}")
            if 检测结果:
                print(检测结果)
            
    
        sj10 = (int(time.mktime(time.localtime(time.time()))))#时间戳
        sj13=random.randrange(100,333)#随礼3位数
        sj13 = f"{sj10}{sj13}"  #13位时间戳组合
######       武汉天源停车      ######
        ptmc = "1504"
        url_wuhanty1 = f"https://api.zhengyakeji.com:4433/pcms/wxMiniApp/parkOrderByNum"
        headers_wuhanty1 = {
            "Host":"api.zhengyakeji.com:4433",
            "Connection":"keep-alive",
            
            "content-type":"application/json",
            "Client-Type":"ClientHome",
            #"Authorization":"Bearer eyJhbGciOiJSUzI1NiIsInR5cCI6IkpXVCJ9.eyJwcm9maWxlVXJsIjpudWxsLCJjbGllbnRJZCI6InBvcnRhbC1hcHAiLCJ1bmlvbklkIjpudWxsLCJ1c2VyX25hbWUiOiJ7XCJ0eXBlXCI6XCJvcGVuSWRcIixcInZhbHVlXCI6XCJvQ0IxWDVIT1pSMWpoUkZkOXkzaDVmajRFSlJBXCJ9Iiwibmlja05hbWUiOiIiLCJvcGVuSWQiOiJvQ0IxWDVIT1pSMWpoUkZkOXkzaDVmajRFSlJBIiwicGhvbmVudW0iOiIiLCJ1dWlkIjpudWxsLCJ1c2VySWQiOm51bGwsImNsaWVudF9pZCI6InBvcnRhbC1hcHAiLCJzY29wZSI6WyJhbGwiXSwiZXhwIjoxNzI5NDQyODgyLCJqdGkiOiJjYWYzMTE3Zi0zNWRkLTRmOWYtYTU1Yy1lYzIwM2M5ZDQ2NmMiLCJtZW1iZXJJZCI6MzMzMzQ3LCJ1c2VybmFtZSI6IiJ9.jH8wemhuH-M0cxn05DBPq2yqlVGuEJz3i_I8nHUoXLlAxoOua6ARIw0Sn25h2EAzivBm0LPf57eKHAZdBluo0Wz1G6omoqsDEnMRDnXw-yB1hqTlkAQPKu2h6137Z7MQa9FkMn800tPFQQEM1q_AC5Mcu6xaaEK1x3MVsPUCsXg-dw0Swfh0FaJoKbfzar1RtfATGH2FJrDJkwVomNAn2IzLWPgelTFdGIpPXq5pNJGWMS5Ou78DNVwvFZsFCg2fTIZQR-bC-BXHaXZDODNwehABLYtIO_p3e-tLmTEypXp6V0xROxrBnIg0ts24vKKwi8FCOpBv_95qrTiImnyyLQ",
            "Accept-Encoding":"gzip,compress,br,deflate",
            "User-Agent":"Mozilla/5.0 (iPhone; CPU iPhone OS 18_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Mobile/15E148 MicroMessenger/8.0.49(0x18003112) NetType/WIFI Language/zh_CN",
            #"Referer":"https://servicewechat.com/wx7a64b4e67db7555c/46/page-frame.html"
        }
        data_wuhanty1 = {
            "vehicleNum":chepai,
            "openId":"",
        }
        try:
            r1 = requests.post(url=url_wuhanty1, headers=headers_wuhanty1, json=data_wuhanty1)
            #r1 = requests.get(url=url_wuhanty1, headers=headers_wuhanty1)
            r1.raise_for_status()
        except:
            print(f"\n请求异常：{chepai}  {ptmc} \n")
        else:
          r11 = r1.text
          #print(r11)
          dz = re.findall('(?<=parkName\":\").*?(?=\")',r11)
          if dz == []:
            with open(rz100, "a", encoding="utf-8") as file:
                file.write(f"{ptmc}-车牌：{chepai}=={r11}\n\n")
          else:
            dz = dz[0]
            sj = re.findall('(?<=parkStartTime\":\").*?(?=\")',r11)
            if sj == []:
                sj = "时间未知"
            else:
                sj = sj[0]
            tl = re.findall('(?<=parkDuration\":\").*?(?=\")',r11)
            if tl == []:
                tl = "时间未知"
            else:
                tl = tl[0]
            je = re.findall('(?<=receivableAmount\":\").*?(?=\")',r11)
            if je == []:
                je = "未知金额"
            else:
                je = je[0]
            text = f"平台：{ptmc}\n车牌：{chepai}\n地址：{dz}\n入场：{sj}\n停留：{tl}\n金额：{je}\n\n"
            print(text)
            检测结果 = 发送检测(text, f"{ptmc}  {chepai}  {sj}")
            if 检测结果:
                print(检测结果)
            
    print(f"第15 湘鄂赣1-4{xhcs}遍运行结束,等待{xhjg}秒继续")
    time.sleep(xhjg)
  print(f"第15 湘鄂赣1-4结束")

def xc16():
  anhuiaqyzm = "85e78d7f43d871819a0252208a6b526f"
  ##安徽安庆验证码
  
  xhcs = 0   #循环次数
  xhjg = xhjg1 * 60#设置分钟数
  for i in range(xhzs):  #循环次数设置
    xhcs = xhcs + 1
    for chepai in 列表车牌:
        chepai1 = urllib.parse.quote(chepai)
        #a=random.randrange(1,3)
        #time.sleep(a)#强制等待
        with open(TZrz0, "r", encoding="utf-8") as tzrz:
            tzrz = tzrz.readlines()[-1].strip()
            if tzrz == "停止":
                sys.exit()#停止运行
            while tzrz == "暂停":
                time.sleep(60)
                with open(TZrz0, "r", encoding="utf-8") as tzrz:
                    tzrz = tzrz.readlines()[-1].strip()
        sj10 = (int(time.mktime(time.localtime(time.time()))))#时间戳
        sj13=random.randrange(100,333)#随礼3位数
        sj13 = f"{sj10}{sj13}"  #13位时间戳组合
######         安徽合肥停宜慧    ######
        ptmc = "1601"
        url_anhuihftyh1 = f"https://api5.hfcsbc.com/tyh-operation/app/orders/detailByVehicle/open"
        headers_anhuihftyh1 = {
            "Host":"api5.hfcsbc.com",
            "Connection":"keep-alive",
            
            "currentDistrictCode":"0551",
            "appVersion":"3.0.8",
            "content-type":"application/json",
            # "clientId":"wx8b401b3c99c5e568",
            "terminalType":"2",
            "clientChannel":"3",
            #"districts":"%E5%90%88%E8%82%A5%E5%B8%82,%E8%9C%80%E5%B1%B1%E5%8C%BA",
            "tenantIds":"2020,40890403851008,2021,38749327261440,139892049085184",
            "Accept-Encoding":"gzip,compress,br,deflate",
            "User-Agent":"Mozilla/5.0 (iPhone; CPU iPhone OS 18_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Mobile/15E148 MicroMessenger/8.0.49(0x18003112) NetType/WIFI Language/zh_CN",
            "Referer":"https://servicewechat.com/wx8b401b3c99c5e568/127/page-frame.html"
        }
        data_anhuihftyh1 = {
            "carPlate":chepai,
            "vehicleType":"02"
        }
        try:
            r1 = requests.post(url=url_anhuihftyh1, headers=headers_anhuihftyh1, json=data_anhuihftyh1)
            #r1 = requests.get(url=url_anhuihftyh1, headers=headers_anhuihftyh1)
            r1.raise_for_status()
        except:
            print(f"\n请求异常：{chepai}  {ptmc} \n")
        else:
          r11 = r1.text
          #print(f"1\n{r11}")
          dz = re.findall('(?<=desc\":\").*?(?=\")',r11)
          if dz == []:
            with open(rz100, "a", encoding="utf-8") as file:
                file.write(f"{ptmc}-车牌：{chepai}=={r11}\n\n")
          else:
            dz1 = dz[0]
            sj = dz[1]
            je = dz[2]
            text = f"平台：{ptmc}\n车牌：{chepai}\n地址：{dz1}\n时间：{sj}\n金额：{je}元\n\n"
            print(text)
            检测结果 = 发送检测(text, f"{ptmc}  {chepai}  {sj}")
            if 检测结果:
                print(检测结果)
            
    
        sj10 = (int(time.mktime(time.localtime(time.time()))))#时间戳
        sj13=random.randrange(100,333)#随礼3位数
        sj13 = f"{sj10}{sj13}"  #13位时间戳组合
######     安徽安庆        ######
        ptmc = "1602"
        url_anhuiaq1 = f"https://api.aqpark.cn/client/common/wx/parkPay/queryParkingOrEscape?vehicle={chepai1}&type=1"
        headers_anhuiaq1 = {
            "Host":"api.aqpark.cn",
            "Connection":"keep-alive",
            "content-type":"application/json;charset=UTF-8",
            "tnartoken":anhuiaqyzm,
            "Accept-Encoding":"gzip,compress,br,deflate",
            "User-Agent":"Mozilla/5.0 (iPhone; CPU iPhone OS 18_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Mobile/15E148 MicroMessenger/8.0.49(0x18003112) NetType/4G Language/zh_CN",
            "Referer":"https://servicewechat.com/wxb3fc07572892768b/69/page-frame.html"
        }
        #r1 = requests.post(url=url_anhuiaq1, headers=headers_anhuiaq1, json=data_anhuiaq1)
        try:
            r1 = requests.get(url=url_anhuiaq1, headers=headers_anhuiaq1)
            r1.raise_for_status()
        except:
            print(f"\n请求异常：{chepai}  {ptmc} \n")
        else:
          r11 = r1.text
          #print(f"2\n{r11}")
          dz = re.findall('(?<=detail\":\").*?(?=\")',r11)
          if dz != []:
            url_anhuiaqdl2 = f"https://api.aqpark.cn/client/common/wx/mini/miniNoAuthLogin"
            headers_anhuiaqdl2 = {
                "Host":"api.aqpark.cn",
                "Connection":"keep-alive",
                
                "content-type":"application/json;charset=UTF-8",
                "tnartoken":"[object Undefined]",
                "Accept-Encoding":"gzip,compress,br,deflate",
                "User-Agent":"Mozilla/5.0 (iPhone; CPU iPhone OS 18_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Mobile/15E148 MicroMessenger/8.0.49(0x18003112) NetType/4G Language/zh_CN",
                "Referer":"https://servicewechat.com/wxb3fc07572892768b/69/page-frame.html"
            }
            data_anhuiaqdl2 = {
                "wxsOpenid":"o9kEG5nGpd1vYHwho820ihMvVGNk"
            }
            try:
                r2 = requests.post(url=url_anhuiaqdl2, headers=headers_anhuiaqdl2, json=data_anhuiaqdl2)
                #r2 = requests.get(url=url_anhuiaqdl2, headers=headers_anhuiaqdl2)
                r2.raise_for_status()
            except:
                print(f"\n请求异常：{chepai}  {ptmc}\n")
            else:
              r22 = r2.text
              #print(r22)
              anhuiaqyzm = re.findall('(?<=token\":\").*?(?=\")',r22)
              anhuiaqyzm = anhuiaqyzm[0]
              url_anhuianaq1 = f"https://api.aqpark.cn/client/common/wx/parkPay/queryParkingOrEscape?vehicle={chepai1}&type=1"
              headers_anhuianaq1 = {
                "Host":"api.aqpark.cn",
                "Connection":"keep-alive",
                "content-type":"application/json;charset=UTF-8",
                "tnartoken":anhuiaqyzm,
                "Accept-Encoding":"gzip,compress,br,deflate",
                "User-Agent":"Mozilla/5.0 (iPhone; CPU iPhone OS 18_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Mobile/15E148 MicroMessenger/8.0.49(0x18003112) NetType/4G Language/zh_CN",
                "Referer":"https://servicewechat.com/wxb3fc07572892768b/69/page-frame.html",
              }
              #r1 = requests.post(url=url_anhuianaq1, headers=headers_anhuianaq1, json=data_anhuianaq1)
              try:
                  r1 = requests.get(url=url_anhuianaq1, headers=headers_anhuianaq1)
              except:
                  print(f"\n请求异常：{chepai}  {ptmc}\n")
              else:
                r11 = r1.text
            #print(f"2\n{r11}")
          dz = re.findall('(?<=parkName\":\").*?(?=\")',r11)
          if dz == []:
            with open(rz100, "a", encoding="utf-8") as file:
                file.write(f"{ptmc}-车牌：{chepai}=={r11}\n\n")
          else:
            dz = dz[0]
            sj = re.findall('(?<=intime\":).*?(?=,)',r11)
            if sj == []:
                sj = "未知"
            else:
                sj = sj[0]
            tl = re.findall('(?<=parkTime\":\").*?(?=\")',r11)
            if tl == []:
                tl = "未知"
            else:
                tl = tl[0]
            je = re.findall('(?<=inphoto\":\").*?(?=\")',r11)
            if je == []:
                je = "未知"
            else:
                je = je[0]
            dz1 = re.findall('(?<=regionName\":\").*?(?=\")',r11)
            if dz1 == []:
                dz1 = "未知"
            else:
                dz1 = dz1[0]
            text = f"平台：{ptmc}\n车牌：{chepai}\n地址：{dz}\n地址：{dz1}\n入场：{sj}\n停留：{tl}\n照片：{je}\n\n"
            print(text)
            检测结果 = 发送检测(text, f"{ptmc}  {chepai}  {sj}")
            if 检测结果:
                print(检测结果)
            
    
        sj10 = (int(time.mktime(time.localtime(time.time()))))#时间戳
        sj13=random.randrange(100,333)#随礼3位数
        sj13 = f"{sj10}{sj13}"  #13位时间戳组合
######        安徽宣城郎溪县     ######
        ptmc = "1603"
        url_anhuixclx1 = f"https://mpark.wisdomep.com/api/v3/mobile/bills?type=plateNo&plateNo={chepai1}&plateNoColor=&operatorId=&pageNum=1&pageSize=1000"
        headers_anhuixclx1 = {
            "Host":"mpark.wisdomep.com",
            "appid":"lx",
            "Accept":"*/*",
            "version":"4.5.1.14",
            "project":"lx",
            "Sec-Fetch-Site":"same-origin",
            "Accept-Language":"zh-CN,zh-Hans;q=0.9",
            "Accept-Encoding":"gzip, deflate, br",
            "platform":"h5",
            "Sec-Fetch-Mode":"cors",
            "Content-Type":"application/json",
            "User-Agent":"Mozilla/5.0 (iPhone; CPU iPhone OS 18_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Mobile/15E148 MicroMessenger/8.0.49(0x18003112) NetType/WIFI Language/zh_CN",
            "Referer":"https://mpark.wisdomep.com/zyt-h5/pages/parkingPay/parkingPay",
            "Connection":"keep-alive",
            "Sec-Fetch-Dest":"empty",
            #"Cookie":"SESSION=YjViMWRiN2MtMmViZS00MTBhLTlmOGYtNjQ0Y2Y5ZGNjNWMy"
        }
        #r1 = requests.post(url=url_anhuixclx1, headers=headers_anhuixclx1, json=data_anhuixclx1)
        try:
            r1 = requests.get(url=url_anhuixclx1, headers=headers_anhuixclx1)
            r1.raise_for_status()
        except:
            print(f"\n请求异常：{chepai}  {ptmc} \n")
        else:
          r11 = r1.text
          #print(f"3\n{r11}")
          dz = re.findall('(?<=parkName\":\").*?(?=\")',r11)
          if dz == []:
            with open(rz100, "a", encoding="utf-8") as file:
                file.write(f"{ptmc}-车牌：{chepai}=={r11}\n\n")
          else:
            dz = dz[0]
            sj = re.findall('(?<=parkStartTime\":\").*?(?=\")',r11)
            if sj == []:
                sj = "未知"
            else:
                sj = sj[0]
            tl = re.findall('(?<=chargeEndTime\":\").*?(?=\")',r11)
            if tl == []:
                tl = "未知"
            else:
                tl = tl[0]
            je = re.findall('(?<=id\":).*?(?=,)',r11)
            if je == []:
                je = "未知"
            else:
                je = je[0]
            url_anhuixclx2 = f"https://mpark.wisdomep.com/api/v3/mobile/bills/{je}"
            headers_anhuixclx2 = {
                "Host":"mpark.wisdomep.com",
                "appid":"lx",
                "Accept":"*/*",
                "version":"4.5.1.14",
                "project":"lx",
                "Sec-Fetch-Site":"same-origin",
                "Accept-Language":"zh-CN,zh-Hans;q=0.9",
                "Accept-Encoding":"gzip, deflate, br",
                "platform":"h5",
                "Sec-Fetch-Mode":"cors",
                "Content-Type":"application/json",
                "User-Agent":"Mozilla/5.0 (iPhone; CPU iPhone OS 18_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Mobile/15E148 MicroMessenger/8.0.49(0x18003112) NetType/WIFI Language/zh_CN",
                "Connection":"keep-alive",
                "Sec-Fetch-Dest":"empty",
                #"Cookie":"SESSION=YjViMWRiN2MtMmViZS00MTBhLTlmOGYtNjQ0Y2Y5ZGNjNWMy",
            }
            #r2 = requests.post(url=url_anhuixclx2, headers=headers_anhuixclx2, json=data_anhuixclx2)
            try:
                r2 = requests.get(url=url_anhuixclx2, headers=headers_anhuixclx2)
                r2.raise_for_status()
            except:
                print(f"\n请求异常：{chepai}  {ptmc}\n")
            else:
              r22 = r2.text
              #print(r22)
              jd = re.findall('(?<=longitude\":\").*?(?=\")',r22)
              wd = re.findall('(?<=latitude\":\").*?(?=\")',r22)
              if jd == []:
                  jd = "未知"
              else:
                  jd = jd[0]
              if wd == []:
                  wd = "未知"
              else:
                  wd = wd[0]
              text = f"平台：{ptmc}\n车牌：{chepai}\n地址：{dz}\n入场：{sj}\n停留：{tl}\n经纬度：{jd},{wd}\n\n"
              print(text)
              检测结果 = 发送检测(text, f"{ptmc}  {chepai}  {sj}")
              if 检测结果:
                  print(检测结果)
              
    
        sj10 = (int(time.mktime(time.localtime(time.time()))))#时间戳
        sj13=random.randrange(100,333)#随礼3位数
        sj13 = f"{sj10}{sj13}"  #13位时间戳组合
######     安徽寿县飞翔        ######
        ptmc = "1604"
        url_anhuisxtc1 = f"https://smart.tnar.cn/msf_fee/fee/calFee"
        headers_anhuisxtc1 = {
            "Host":"smart.tnar.cn",
            "Connection":"keep-alive",
            
            "Authorization":"",
            "content-type":"application/json",
            "Accept-Encoding":"gzip,compress,br,deflate",
            "User-Agent":"Mozilla/5.0 (iPhone; CPU iPhone OS 18_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Mobile/15E148 MicroMessenger/8.0.49(0x18003112) NetType/4G Language/zh_CN",
            "Referer":"https://servicewechat.com/wx080393b1d9c64795/99/page-frame.html"
        }
        data_anhuisxtc1 = {
            "carId":chepai,
            "carType":"1"
        }
        try:
            r1 = requests.post(url=url_anhuisxtc1, headers=headers_anhuisxtc1, json=data_anhuisxtc1)
            #r1 = requests.get(url=url_anhuisxtc1, headers=headers_anhuisxtc1)
            r1.raise_for_status()
        except:
            print(f"\n请求异常：{chepai}  {ptmc} \n")
        else:
          r11 = r1.text
          #print(f"4\n{r11}")
          dz = re.findall('(?<=parkName\":\").*?(?=\")',r11)
          if dz == []:
              with open(rz100, "a", encoding="utf-8") as file:
                  file.write(f"{ptmc}-车牌：{chepai}=={r11}\n\n")
          else:
            dz = dz[0]
            sj = re.findall('(?<=billTime\":\").*?(?=\")',r11)
            if sj == []:
                sj = "未知"
            else:
                sj = sj[0]
            tl = re.findall('(?<=parkTimeStr\":\").*?(?=\")',r11)
            if tl == []:
                tl = "未知"
            else:
                tl = tl[0]
            je = re.findall('(?<=memberTypeDesc\":\").*?(?=\")',r11)
            if je == []:
                je = "未知"
            else:
                je = je[0]
            zp = re.findall('(?<=inPhoto\":\").*?(?=\")',r11)
            if zp == []:
                zp = "未知"
            else:
                zp = zp[0]
            text = f"平台：{ptmc}\n车牌：{chepai}--{je}\n地址：{dz}\n入场：{sj}\n停留：{tl}\n照片：{zp}\n\n"
            print(text)
            检测结果 = 发送检测(text, f"{ptmc}  {chepai}  {sj}")
            if 检测结果:
                print(检测结果)
            
    
        sj10 = (int(time.mktime(time.localtime(time.time()))))#时间戳
        sj13=random.randrange(100,333)#随礼3位数
        sj13 = f"{sj10}{sj13}"  #13位时间戳组合
######      安徽淮南       ######
        ptmc = "1605"
        cpsl = len(chepai)#车牌数量长度
        if cpsl == 7:
            cpys = 1#蓝牌
        if cpsl == 8:
            cpys = 5#绿牌
        url_anhuicztc1 = f"http://park.hnjfzhbc.com/rfwechat/merger/payment/get/toPay/record/page.do"
        headers_anhuicztc1 = {
            "Host":"park.hnjfzhbc.com",
            "Accept":"application/json, text/plain, */*",
            "timestamp":"1728206087",
            "Accept-Language":"zh-CN,zh-Hans;q=0.9",
            "Accept-Encoding":"gzip, deflate",
            "token":"",
            "Content-Type":"application/json;charset=UTF-8",
            "Origin":"http://park.hnjfzhbc.com",
            
            "User-Agent":"Mozilla/5.0 (iPhone; CPU iPhone OS 18_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Mobile/15E148 MicroMessenger/8.0.49(0x18003112) NetType/WIFI Language/zh_CN",
            "Referer":"http://park.hnjfzhbc.com/rfwechat/pages/parkPayment/dist/static/searchPayment?openid=odks06BLAug5DSN80kbZYAlURh2k&_t=1728205684464",
            "Connection":"keep-alive",
            "Cookie":"JSESSIONID=4F6516B0378A76D510E2B468C64FF40D; UID=ebb6e335779540649d3590df931c6156"
        }
        data_anhuicztc1 = {
            "plateNumber":chepai,
            "plateColor":cpys,
            "pageNo":1,
            "pageSize":10
        }
        try:
            r1 = requests.post(url=url_anhuicztc1, headers=headers_anhuicztc1, json=data_anhuicztc1)
            #r1 = requests.get(url=url_anhuicztc1, headers=headers_anhuicztc1)
            r1.raise_for_status()
        except:
            print(f"\n请求异常：{chepai}  {ptmc} \n")
        else:
          r11 = r1.text
          #print(f"5\n{r11}")
          dz = re.findall('(?<=carParkName\":\").*?(?=\")',r11)
          if dz == []:
              with open(rz100, "a", encoding="utf-8") as file:
                  file.write(f"{ptmc}-车牌：{chepai}=={r11}\n\n")
          else:
            dz = dz[0]
            sj = re.findall('(?<=enterTime\":\").*?(?=\")',r11)
            if sj == []:
                sj = "时间未知"
            else:
                sj = sj[0]
            tl = re.findall('(?<=parkTimeCN\":\").*?(?=\")',r11)
            if tl == []:
                tl = "时间未知"
            else:
                tl = tl[0]
            je = re.findall('(?<=leaveTime\":\").*?(?=\")',r11)
            if je == []:
                je = "未知"
            else:
                je = je[0]
            zp = re.findall('(?<=imageUrl\":\").*?(?=\")',r11)
            if zp == []:
                zp = "未知"
            else:
                zp = zp[0]
            jd = re.findall('(?<=longitude\":\").*?(?=\")',r11)
            wd = re.findall('(?<=latitude\":\").*?(?=\")',r11)
            if jd == []:
                jd = "未知"
            else:
                jd = jd[0]
            if wd == []:
                wd = "未知"
            else:
                wd = wd[0]
            text = f"平台：{ptmc}\n车牌：{chepai}\n地址：{dz}\n入场：{sj}\n停留：{tl}\n离开：{je}\n照片：{zp}\n经纬度：{jd},{wd}\n\n"
            print(text)
            检测结果 = 发送检测(text, f"{ptmc}  {chepai}  {sj}")
            if 检测结果:
                print(检测结果)
            

        sj10 = (int(time.mktime(time.localtime(time.time()))))#时间戳
        sj13=random.randrange(100,333)#随礼3位数
        sj13 = f"{sj10}{sj13}"  #13位时间戳组合
######      安徽皖东行       ######
        ptmc = "1606"
        url_anhuiwdx1 = f"https://czsys.ahwex.cn/mobile/consumeRecord/v1/listMa"
        headers_anhuiwdx1 = {
            "Host":"czsys.ahwex.cn",
            "Accept":"application/json, text/plain, */*",
            "Sec-Fetch-Site":"same-origin",
            "Accept-Language":"zh-CN,zh-Hans;q=0.9",
            "Accept-Encoding":"gzip, deflate, br",
            "Sec-Fetch-Mode":"cors",
            "Content-Type":"application/json;charset=UTF-8",
            "Origin":"https://czsys.ahwex.cn",
            "User-Agent":"Mozilla/5.0 (iPhone; CPU iPhone OS 18_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Mobile/15E148 MicroMessenger/8.0.49(0x18003112) NetType/WIFI Language/zh_CN",
            "Referer":"https://czsys.ahwex.cn/h5/index.html?0=",
            
            "Connection":"keep-alive",
            "Sec-Fetch-Dest":"empty"
        }
        data_anhuiwdx1 = {
            "signStr":"",
            "RT":"",
            "carNums":chepai,
            "companyId":"0"
        }
        try:
            r1 = requests.post(url=url_anhuiwdx1, headers=headers_anhuiwdx1, json=data_anhuiwdx1)
            #r1 = requests.get(url=url_anhuiwdx1, headers=headers_anhuiwdx1)
            r1.raise_for_status()
        except:
            print(f"\n请求异常：{chepai}  {ptmc} \n")
        else:
          r11 = r1.text
          #print(f"6\n{r11}")
          dz = re.findall('(?<=parking\":\").*?(?=\")',r11)
          if dz == []:
              with open(rz100, "a", encoding="utf-8") as file:
                  file.write(f"{ptmc}-车牌：{chepai}=={r11}\n\n")
          else:
            dz = dz[0]
            sj = re.findall('(?<=carInTime\":).*?(?=,)',r11)
            if sj == []:
                sj = "时间未知"
            else:
                sj = sj[0]#获取时间戳  转换日期
                sj = sj[0:10]#十位时间戳
                sj = int(sj)#转化数字
                sj = datetime.datetime.fromtimestamp(sj)#转换日期
            tl = re.findall('(?<=carOutTime\":).*?(?=,)',r11)
            if tl == []:
                tl = "时间未知"
            else:
                tl = tl[0]#获取时间戳  转换日期
                tl = tl[0:10]#十位时间戳
                tl = int(tl)#转化数字
                tl = datetime.datetime.fromtimestamp(tl)#转换日期
            je = re.findall('(?<=carInNumPic\":\").*?(?=\")',r11)
            if je == []:
                je = "未知金额"
            else:
                je = je[0]
            zp = re.findall('(?<=carOutNumPic\":\").*?(?=\")',r11)
            if zp == []:
                zp = "未知"
            else:
                zp = zp[0]
            text = f"平台：{ptmc}\n车牌：{chepai}\n地址：{dz}\n入场：{sj}\n停留：{tl}\n照片：{je}\n照片：{zp}\n\n"
            print(text)
            检测结果 = 发送检测(text, f"{ptmc}  {chepai}  {sj}")
            if 检测结果:
                print(检测结果)
            
    
        sj10 = (int(time.mktime(time.localtime(time.time()))))#时间戳
        sj13=random.randrange(100,333)#随礼3位数
        sj13 = f"{sj10}{sj13}"  #13位时间戳组合
######      安徽芜湖芜优       ######
        ptmc = "1607"
        url_anhuiwhtc1 = f"https://parking.whcsbc.com/app/api/objs/Car/carBillList?licensePlate={chepai1}&syncFlag=0&plateColor=1"
        headers_anhuiwhtc1 = {
            "Host":"parking.whcsbc.com",
            "Accept":"*/*",
            "Sec-Fetch-Site":"same-origin",
            "rid":"",
            "source":"wxopen",
            "X-Token":"48a00466e4864bdab4c42416757c74a4",
            "os":"ios",
            "thToken":"4ae1f03955c64939966624cd8a3cb80a",
            "Sec-Fetch-Mode":"cors",
            "Accept-Language":"zh-CN,zh-Hans;q=0.9",
            "User-Agent":"Mozilla/5.0 (iPhone; CPU iPhone OS 18_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Mobile/15E148 MicroMessenger/8.0.49(0x18003112) NetType/4G Language/zh_CN",
            "Referer":"https://parking.whcsbc.com/",
            "Accept-Encoding":"gzip, deflate, br",
            "Connection":"keep-alive",
            "Content-Type":"application/json",
            "Sec-Fetch-Dest":"empty"
        }
        #r1 = requests.post(url=url_anhuiwhtc1, headers=headers_anhuiwhtc1, json=data_anhuiwhtc1)
        try:
            r1 = requests.get(url=url_anhuiwhtc1, headers=headers_anhuiwhtc1)
            r1.raise_for_status()
        except:
            pass
        else:
          r11 = r1.text
          #print(f"7\n{r11}")
          dz = re.findall('(?<=parkingName\":\").*?(?=\")',r11)
          if dz == []:
              with open(rz100, "a", encoding="utf-8") as file:
                  file.write(f"{ptmc}-车牌：{chepai}=={r11}\n\n")
          else:
            dz = dz[0]
            sj = re.findall('(?<=accessInTime\":).*?(?=,)',r11)
            if sj == []:
                sj = "未知"
            else:
                sj = sj[0]#获取时间戳  转换日期
                sj = sj[0:10]#十位时间戳
                sj = int(sj)#转化数字
                sj = datetime.datetime.fromtimestamp(sj)#转换日期
            tl = re.findall('(?<=accessOutTime\":).*?(?=,)',r11)
            if tl == []:
                tl = "未知"
            else:
                tl = tl[0]#获取时间戳  转换日期
                tl = tl[0:10]#十位时间戳
                tl = int(tl)#转化数字
                tl = datetime.datetime.fromtimestamp(tl)#转换日期
            je = re.findall('(?<=orderUuid\":\").*?(?=\")',r11)
            if je == []:
                je = "未知"
            else:
                je = je[0]
            url_anhuiwhtc2 = f"https://parking.whcsbc.com/app/api/objs/Payment/detail?inUuid={je}"
            headers_anhuiwhtc2 = {
                "Host":"parking.whcsbc.com",
                "Accept":"*/*",
                "Sec-Fetch-Site":"same-origin",
                "rid":"",
                "source":"wxopen",
                "X-Token":"48a00466e4864bdab4c42416757c74a4",
                "os":"ios",
                "thToken":"4ae1f03955c64939966624cd8a3cb80a",
                "Sec-Fetch-Mode":"cors",
                "Accept-Language":"zh-CN,zh-Hans;q=0.9",
                "User-Agent":"Mozilla/5.0 (iPhone; CPU iPhone OS 18_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Mobile/15E148 MicroMessenger/8.0.49(0x18003112) NetType/4G Language/zh_CN",
                "Referer":"https://parking.whcsbc.com/page/parkingpay/pay?inUuid=8a0f9c521e1c4b558128d39e635f61cb&parkingCode=1012111264O1EMA4J6TXD",
                "Accept-Encoding":"gzip, deflate, br",
                "Connection":"keep-alive",
                "Content-Type":"application/json",
                "Sec-Fetch-Dest":"empty",
            }
            #r2 = requests.post(url=url_anhuiwhtc2, headers=headers_anhuiwhtc2, json=data_anhuiwhtc2)
            try:
                r2 = requests.get(url=url_anhuiwhtc2, headers=headers_anhuiwhtc2)
                r2.raise_for_status()
            except:
                print(f"\n请求异常：{chepai}  {ptmc}\n")
            else:
              r22 = r2.text
              dz1 = re.findall('(?<=parkingRegion\":\").*?(?=\")',r22)
              if dz1 == []:
                dz1 = "未知"
              else:
                dz1 = dz1[0]
              text = f"平台：{ptmc}\n车牌：{chepai}\n地址：{dz}\n地址：{dz1}\n入场：{sj}\n停留：{tl}\n\n"
              print(text)
              检测结果 = 发送检测(text, f"{ptmc}  {chepai}  {sj}")
              if 检测结果:
                  print(检测结果)
              
    
        sj10 = (int(time.mktime(time.localtime(time.time()))))#时间戳
        sj13=random.randrange(100,333)#随礼3位数
        sj13 = f"{sj10}{sj13}"  #13位时间戳组合
######       安徽蚌埠停车      ######
        ptmc = "1608"
        url_anhuibg1 = f"https://parking.bbcttccd.com/gateway.do?t=1728217719064"
        headers_anhuibg1 = {
            "Host":"parking.bbcttccd.com",
            "Accept":"*/*",
            "Sec-Fetch-Site":"same-origin",
            "Accept-Language":"zh-CN,zh-Hans;q=0.9",
            "X-H5-API-TOKEN":"",
            "Sec-Fetch-Mode":"cors",
            "Accept-Encoding":"gzip, deflate, br",
            "Origin":"https://parking.bbcttccd.com",
            
            "User-Agent":"Mozilla/5.0 (iPhone; CPU iPhone OS 18_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Mobile/15E148 MicroMessenger/8.0.49(0x18003112) NetType/4G Language/zh_CN",
            #"Referer":"https://parking.bbcttccd.com/h5/parking-pay/pay/scan-pay?__authed=1&plate=%E4%BA%ACA888887&parkId=230228162848&code=091McQ0w3WMxC33Ewz0w3ovP5L1McQ0W&state=1",
            "Connection":"keep-alive",
            "Content-Type":"application/json",
            "Sec-Fetch-Dest":"empty"
        }
        data_anhuibg1 = {
            "method":"parking.openapi.v1.h5.queryBill",
            "channel_id":"",
            "park_id":"230228162848",
            "authCode":"",
            "plate":chepai,
            "berthId":"",
            "fromPda":"",
            "app_id":"",
            "sign_type":"NONE"
        }
        try:
            r1 = requests.post(url=url_anhuibg1, headers=headers_anhuibg1, json=data_anhuibg1)
            #r1 = requests.get(url=url_anhuibg1, headers=headers_anhuibg1)
            r1.raise_for_status()
        except:
            print(f"\n请求异常：{chepai}  {ptmc} \n")
        else:
          r11 = r1.text
          #print(f"8\n{r11}")
          dz = re.findall('(?<=parkName\":\").*?(?=\")',r11)
          if dz == []:
              with open(rz100, "a", encoding="utf-8") as file:
                  file.write(f"{ptmc}-车牌：{chepai}=={r11}\n\n")
          else:
            dz = dz[0]
            sj = re.findall('(?<=exitTime\":\").*?(?=\")',r11)
            if sj == []:
                sj = "未知"
            else:
                sj = sj[0]
                sj = sj[0:19]
            tl = re.findall('(?<=enterTime\":\").*?(?=\")',r11)
            if tl == []:
                tl = "未知"
            else:
                tl = tl[0]
            je = re.findall('(?<=msg\":\").*?(?=\")',r11)
            if je == []:
                je = "未知"
            else:
                je = je[0]
            zp = re.findall('(?<=enterImg\":\").*?(?=\")',r11)
            if zp == []:
                zp = "未知"
            else:
                zp = zp[0]
            text = f"平台：{ptmc}\n车牌：{chepai}\n地址：{dz}\n入场：{sj}\n停留：{tl}\n金额：{je}\n照片：{zp}\n\n"
            print(text)
            检测结果 = 发送检测(text, f"{ptmc}  {chepai}  {sj}")
            if 检测结果:
                print(检测结果)
            
    
        sj10 = (int(time.mktime(time.localtime(time.time()))))#时间戳
        sj13=random.randrange(100,333)#随礼3位数
        sj13 = f"{sj10}{sj13}"  #13位时间戳组合
######      安徽诚益       ######
        ptmc = "1609"
        url_anhuicy1 = f"https://gw.chengyipark.com/park-core/payrecord/parkCoreCarlogHistory/getByCarNoList?carNo={chepai1}&phoneNum="
        headers_anhuicy1 = {
            "Host":"gw.chengyipark.com",
            "Connection":"keep-alive",
            "content-type":"application/json",
            "authorization":"[object Null]",
            "Accept-Encoding":"gzip,compress,br,deflate",
            "User-Agent":"Mozilla/5.0 (iPhone; CPU iPhone OS 18_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Mobile/15E148 MicroMessenger/8.0.49(0x18003112) NetType/WIFI Language/zh_CN",
            "Referer":"https://servicewechat.com/wx316cd2e581d05936/85/page-frame.html"
        }
        #r1 = requests.post(url=url_anhuicy1, headers=headers_anhuicy1, json=data_anhuicy1)
        try:
            r1 = requests.get(url=url_anhuicy1, headers=headers_anhuicy1)
            r1.raise_for_status()
        except:
            print(f"\n请求异常：{chepai}  {ptmc} \n")
        else:
          r11 = r1.text
          #print(f"9\n{r11}")
          dz = re.findall('(?<=parkName\":\").*?(?=\")',r11)
          if dz == []:
              with open(rz100, "a", encoding="utf-8") as file:
                  file.write(f"{ptmc}-车牌：{chepai}=={r11}\n\n")
          else:
            dz = dz[-1]
            sj = re.findall('(?<=createTime\":\").*?(?=\")',r11)
            if sj == []:
                sj = "时间未知"
            else:
                sj = sj[-1]
            tl = re.findall('(?<=monthlycardName\":\").*?(?=\")',r11)
            if tl == []:
                tl = "时间未知"
            else:
                tl = tl[-1]
            je = re.findall('(?<=carNoMiniImage\":\").*?(?=\")',r11)
            if je == []:
                je = "未知金额"
            else:
                je = je[-1]
            sjh = re.findall('(?<=phone\":\").*?(?=\")',r11)
            if sjh == []:
                sjh = "未知"
            else:
                sjh = sjh[-1]
            text = f"平台：{ptmc}\n车牌：{chepai}\n地址：{dz}\n入场：{sj}\n性质：{tl}\n手机：{sjh}\n照片：{je}\n\n"
            print(text)
            检测结果 = 发送检测(text, f"{ptmc}  {chepai}  {sj}")
            if 检测结果:
                print(检测结果)
            
    print(f"第16 安徽1-9{xhcs}遍运行结束,等待{xhjg}秒继续")
    time.sleep(xhjg)
  print(f"第16 安徽1-9结束")


def xc17():
  rytyzm = "c59fe9d902446ac66237c1479cbbfba1"
######      江苏南通如意停       ######
  
  xhcs = 0   #循环次数
  xhjg = xhjg1 * 60#设置分钟数
  for i in range(xhzs):  #循环次数设置
    xhcs = xhcs + 1
    for chepai in 列表车牌:
        chepai1 = urllib.parse.quote(chepai)
        #a=random.randrange(1,3)
        #time.sleep(a)#强制等待
        with open(TZrz0, "r", encoding="utf-8") as tzrz:
            tzrz = tzrz.readlines()[-1].strip()
            if tzrz == "停止":
                sys.exit()#停止运行
            while tzrz == "暂停":
                time.sleep(60)
                with open(TZrz0, "r", encoding="utf-8") as tzrz:
                    tzrz = tzrz.readlines()[-1].strip()
        sj10 = (int(time.mktime(time.localtime(time.time()))))#时间戳
        sj13=random.randrange(100,333)#随礼3位数
        sj13 = f"{sj10}{sj13}"  #13位时间戳组合
######      🆔港城e停车       ######
        cpsl = len(chepai)
        if cpsl == 7:
            plateColor = 1#蓝牌
        if cpsl == 8:
            plateColor = 5#绿牌
        ptmc = "1701"
        url_gcetc1 = f"http://www.zjghbgc.com/wechat/wechat/toBillDetail"
        headers_gcetc1 = {
            "Host":"www.zjghbgc.com",
            "Accept":"application/json, text/javascript, */*; q=0.01",
            "X-Requested-With":"XMLHttpRequest",
            "Accept-Language":"zh-CN,zh-Hans;q=0.9",
            "Accept-Encoding":"gzip, deflate",
            "Content-Type":"application/x-www-form-urlencoded; charset=UTF-8",
            "Origin":"http://www.zjghbgc.com",
            "User-Agent":"Mozilla/5.0 (iPhone; CPU iPhone OS 18_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Mobile/15E148 MicroMessenger/8.0.49(0x18003112) NetType/WIFI Language/zh_CN",
            "Connection":"keep-alive",
            #"Referer":"http://www.zjghbgc.com/wechat/wechat/toParkInfoPay?data=0,null,1,0&code=061PHmFa1Dg7bI0FW7Ha1m8cbF3PHmFO&state=0",
            
            #"Cookie":"JSESSIONID=EFD661AC4427962BC395E76751B7795E"
        }
        data_gcetc1 = f"isDefault=0&dealerId=0&payType=2&openId=&buyerId=&userId=&sourceType=0&isNoPlateCar=0&plateNo={chepai1}&plateColor={plateColor}&osType="
        try:
            r1 = requests.post(url=url_gcetc1, headers=headers_gcetc1, data=data_gcetc1)
        #r1 = requests.get(url=url_gcetc1, headers=headers_gcetc1)
            r1.raise_for_status()
        except:
            print(f"\n请求异常：{chepai}  {ptmc} \n")
        else:
          r11 = r1.text
        #print(r11)
          dz = re.findall('(?<=data\":\").*?(?=\")',r11)
          if dz == []:
            with open(rz100, "a", encoding="utf-8") as file:
                file.write(f"{ptmc}-车牌：{chepai}=={r11}\n\n")
          else:
            url_gcetc2 = f"http://www.zjghbgc.com/wechat/wechat/onsite/getParkRecordList"
            headers_gcetc2 = {
                "Host":"www.zjghbgc.com",
                "Accept":"application/json, text/javascript, */*; q=0.01",
                "X-Requested-With":"XMLHttpRequest",
                "Accept-Language":"zh-CN,zh-Hans;q=0.9",
                "Accept-Encoding":"gzip, deflate",
                "Content-Type":"application/x-www-form-urlencoded; charset=UTF-8",
                "Origin":"http://www.zjghbgc.com",
                "User-Agent":"Mozilla/5.0 (iPhone; CPU iPhone OS 18_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Mobile/15E148 MicroMessenger/8.0.49(0x18003112) NetType/WIFI Language/zh_CN",
                "Connection":"keep-alive",
                #"Referer":"http://www.zjghbgc.com/wechat/wechat/onsite/costList?dealerId=0&plateNo=%E8%8B%8FUB5608&plateColor=1&code=0019vP000ZcjQS13wQ20087ku819vP0T&state=0",
                
                #"Cookie":"JSESSIONID=451E0EAC1BDC2C8F1EAA9C2C21EAB528"
            }
            data_gcetc2 = f"lastCode=0&pageSize=10&requestType=4&openId={gcetcyzm}&plateNo={chepai1}&plateColor={plateColor}&dealerId=0"
            try:
                r2 = requests.post(url=url_gcetc2, headers=headers_gcetc2, data=data_gcetc2)
            #r2 = requests.get(url=url_gcetc2, headers=headers_gcetc2)
                r2.raise_for_status()
            except:
                print(f"\n请求异常：{chepai}  {ptmc}\n")
            else:
              r22 = r2.text
              dz = re.findall('(?<=parkingName\":\").*?(?=\")',r22)
              if dz == []:
                dz = "未知"
              else:
                dz = dz[0]
              sj = re.findall('(?<=parkStartTime\":\").*?(?=\")',r22)
              if sj == []:
                sj = "时间未知"
              else:
                sj = sj[0]
              tl = re.findall('(?<=parkPeriodTime\":\").*?(?=\")',r22)
              je = re.findall('(?<=parkEndTime\":\").*?(?=\")',r22)
              if tl == []:
                tl = "时间未知"
              else:
                tl = tl[0]
              if je == []:
                je = "未知金额"
              else:
                je = je[0]
              text = f"平台：{ptmc}\n车牌：{chepai}\n地址：{dz}\n入场：{sj}\n停留：{tl}\n离开：{je}\n\n"
              print(text)
              检测结果 = 发送检测(text, f"{ptmc}  {chepai}  {sj}")
              if 检测结果:
                  print(检测结果)
              
    
        sj10 = (int(time.mktime(time.localtime(time.time()))))#时间戳
        sj13=random.randrange(100,333)#随礼3位数
        sj13 = f"{sj10}{sj13}"  #13位时间戳组合
######      🆔江苏南通如意停       #####
        ptmc = "1702"
        cp = chepai[2:7]#后5位
        url_jsryt1 = f"https://www.ntryt.com/client/common/wx/parkPay/plateFuzzy?vehicle={cp}&type=1"
        headers_jsryt1 = {
            "Host":"www.ntryt.com",
            "Connection":"keep-alive",
            "content-type":"application/json;charset=UTF-8",
            #"tnartoken":"334611162d45d3cb34536221fc149f4d",
            "Accept-Encoding":"gzip,compress,br,deflate",
            "User-Agent":"Mozilla/5.0 (iPhone; CPU iPhone OS 18_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Mobile/15E148 MicroMessenger/8.0.49(0x18003112) NetType/WIFI Language/zh_CN",
            #"Referer":"https://servicewechat.com/wx28d01a03094bbf46/41/page-frame.html"
        }
        #r1 = requests.post(url=url_jsryt1, headers=headers_jsryt1, json=data_jsryt1)
        try:
            r1 = requests.get(url=url_jsryt1, headers=headers_jsryt1)
            r1.raise_for_status()
        except:
            print(f"\n请求异常：{chepai}  {ptmc} \n")
        else:
          r11 = r1.text
          #print(r11)
          dz = re.findall('(?<="code":0,"data\":\[).*?(?=\])',r11)
          if dz == []:
              with open(rz100, "a", encoding="utf-8") as file:
                  file.write(f"{ptmc}-车牌：{chepai}=={r11}\n\n")
          else:
            dz = dz[0]
            if chepai in dz:
              #print("包含")
              url_jsryt2 = f"https://www.ntryt.com/client/common/wx/parkPay/selectCarOweBillInfo?carId={chepai1}"
              headers_jsryt2 = {
                "Host":"www.ntryt.com",
                "Connection":"keep-alive",
                "content-type":"application/json;charset=UTF-8",
                "tnartoken":rytyzm,
                "Accept-Encoding":"gzip,compress,br,deflate",
                "User-Agent":"Mozilla/5.0 (iPhone; CPU iPhone OS 18_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Mobile/15E148 MicroMessenger/8.0.49(0x18003112) NetType/WIFI Language/zh_CN",
                "Referer":"https://servicewechat.com/wx28d01a03094bbf46/41/page-frame.html",
              }
              #r2 = requests.post(url=url_jsryt2, headers=headers_jsryt2, json=data_jsryt2)
              try:
                  r2 = requests.get(url=url_jsryt2, headers=headers_jsryt2)
                  r2.raise_for_status()
              except:
                  print(f"\n请求异常：{chepai}  {ptmc}\n")
              else:
                r22 = r2.text
                #print(r22)
                detail = re.findall('(?<=detail\":\").*?(?=\")',r22)
                if detail == []:
                    print
                else:
                  detail = detail[0]
                  if detail == "登录凭证已失效，请重新登录":
                  #print("江苏如意停-需要更新")
                  #更新koken
                    url_jsryt3 = f"https://www.ntryt.com/client/common/wx/mini/miniNoAuthLogin"
                    headers_jsryt3 = {
                        "Host":"www.ntryt.com",
                        "Connection":"keep-alive",
                        
                        "content-type":"application/json;charset=UTF-8",
                        "tnartoken":"[object Undefined]",
                        "Accept-Encoding":"gzip,compress,br,deflate",
                        "User-Agent":"Mozilla/5.0 (iPhone; CPU iPhone OS 18_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Mobile/15E148 MicroMessenger/8.0.49(0x18003112) NetType/4G Language/zh_CN",
                        "Referer":"https://servicewechat.com/wx28d01a03094bbf46/41/page-frame.html"
                    }
                    data_jsryt3 = {
                        "wxsOpenid":"oOnc-471PAnwbRd3JsKV6Cjz5y9c"
                    }
                    try:
                        r3 = requests.post(url=url_jsryt3, headers=headers_jsryt3, json=data_jsryt3)
                #r3 = requests.get(url=url_jsryt3, headers=headers_jsryt3)
                        r3.raise_for_status()
                    except:
                        print(f"\n请求异常：{chepai}  {ptmc}\n")
                    else:
                      r33 = r3.text
                    rytyzm = re.findall('(?<=token\":\").*?(?=\")',r33)
                    rytyzm = rytyzm[0]
                    url_jsryt2 = f"https://www.ntryt.com/client/common/wx/parkPay/selectCarOweBillInfo?carId={chepai1}"
                    headers_jsryt2 = {
                      "Host":"www.ntryt.com",
                      "Connection":"keep-alive",
                      "content-type":"application/json;charset=UTF-8",
                      "tnartoken":rytyzm,
                      "Accept-Encoding":"gzip,compress,br,deflate",
                      "User-Agent":"Mozilla/5.0 (iPhone; CPU iPhone OS 18_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Mobile/15E148 MicroMessenger/8.0.49(0x18003112) NetType/WIFI Language/zh_CN",
                      "Referer":"https://servicewechat.com/wx28d01a03094bbf46/41/page-frame.html",
                    }
                  #r2 = requests.post(url=url_jsryt2, headers=headers_jsryt2, json=data_jsryt2)
                    try:
                        r2 = requests.get(url=url_jsryt2, headers=headers_jsryt2)
                        r2.raise_for_status()
                    except:
                        print(f"\n请求异常：{chepai}  {ptmc}\n")
                    else:
                      r22 = r2.text
                r22 = r2.text
                dz = re.findall('(?<=parkName\":\").*?(?=\")',r22)
                if dz == []:
                    print
                else:
                    dz = dz[0]
                dz1 = re.findall('(?<=regionName\":\").*?(?=\")',r22)
                if dz1 == []:
                    print
                else:
                    dz1 = dz1[0]
                sj = re.findall('(?<=intime\":).*?(?=\,)',r22)
                if sj == []:
                    sj = "时间未知"
                else:
                    sj = sj[0]
                tl = re.findall('(?<=outtime\":).*?(?=\,)',r22)
                je = re.findall('(?<=inphoto\":\").*?(?=\")',r22)
                if tl == []:
                    tl = "时间未知"
                else:
                    tl = tl[0]
                if je == []:
                    je = "未知金额"
                else:
                    je = je[0]
                text = f"平台：{ptmc}\n车牌：{chepai}\n地址：{dz}\n地址：{dz1}\n入场：{sj}\n离开：{tl}\n照片：{je}\n\n"
                print(text)
                检测结果 = 发送检测(text, f"{ptmc}  {chepai}  {sj}")
                if 检测结果:
                    print(检测结果)
                
    
        sj10 = (int(time.mktime(time.localtime(time.time()))))#时间戳
        sj13=random.randrange(100,333)#随礼3位数
        sj13 = f"{sj10}{sj13}"  #13位时间戳组合
######        🆔江苏乐泊停车     ######
        ptmc = "1703"
        url_lbtc1 = f"https://parking.lebochelian.com/api/v2/orders/parking-fee"
        headers_lbtc1 = {
            "Host":"parking.lebochelian.com",
            "Connection":"keep-alive",
            
            "content-type":"application/json",
            "Accept-Encoding":"gzip,compress,br,deflate",
            "User-Agent":"Mozilla/5.0 (iPhone; CPU iPhone OS 18_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Mobile/15E148 MicroMessenger/8.0.49(0x18003112) NetType/4G Language/zh_CN",
            "Referer":"https://servicewechat.com/wx9a0d589f4601c123/152/page-frame.html"
        }
        data_lbtc1 = {
            "plateNum":chepai,
            "plateColor":"10",
            "parkCode":"",
            "payableOrders":[],
            "coupons":[],
            "uniqueId":"",
            "platformType":"10"
        }
        try:
            r1 = requests.post(url=url_lbtc1, headers=headers_lbtc1, json=data_lbtc1)
            #r1 = requests.get(url=url_lbtc1, headers=headers_lbtc1)
            r1.raise_for_status()
        except:
            print(f"\n请求异常：{chepai}  {ptmc} \n")
        else:
          r11 = r1.text
          dz = re.findall('(?<=parkName\":\").*?(?=\")',r11)
          if dz == []:
            with open(rz100, "a", encoding="utf-8") as file:
                file.write(f"{ptmc}-车牌：{chepai}=={r11}\n\n")
          else:
            dz = dz[0]
            sj = re.findall('(?<=feeStart\":).*?(?=\,)',r11)
            if sj == []:
                sj = "时间未知"
            else:
                sj = sj[0]
            tl = re.findall('(?<=duration\":).*?(?=\,)',r11)
            if tl == []:
                tl = "时间未知"
            else:
                tl = tl[0]
                tl = int(tl)#字符串 转换数字 
                # 秒数  转换?天?小时?分钟?秒
                m, s = divmod(tl, 60)#变量秒数,秒数
                h, m = divmod(m, 60)#转换分钟数
                d, h = divmod(h, 24)#转换天数+小时
                tl = f"{d}天{h}时{m}分{s}秒"
            je = re.findall('(?<=amount\":).*?(?=\,)',r11)
            if je == []:
                je = "未知金额"
            else:
                je = je[0]
                je = int(je) / 100
            zp = re.findall('(?<=entryImage\":\").*?(?=\")',r11)
            if zp == []:
                zp = "未知"
            else:
                zp = zp[0]
            text = f"平台：{ptmc}\n车牌：{chepai}\n地址：{dz}\n入场：{sj}\n停留：{tl}\n金额：{je}\n照片：{zp}\n\n"
            print(text)
            检测结果 = 发送检测(text, f"{ptmc}  {chepai}  {sj}")
            if 检测结果:
                print(检测结果)
            
    
        sj10 = (int(time.mktime(time.localtime(time.time()))))#时间戳
        sj13=random.randrange(100,333)#随礼3位数
        sj13 = f"{sj10}{sj13}"  #13位时间戳组合
######      🆔江苏常州江东停车       ######
        ptmc = "1704"
        url_jsczjiangdong1 = f"https://www.jiangdzy.com/Lock/inter_json/user_all_record_list_unpay.do"
        headers_jsczjiangdong1 = {
            "Host":"www.jiangdzy.com",
            "Origin":"https://www.jiangdzy.com",
            "Content-Type":"application/x-www-form-urlencoded; charset=UTF-8",
            "Accept-Language":"zh-CN,zh-Hans;q=0.9",
            "Accept-Encoding":"gzip, deflate, br",
            "Connection":"keep-alive",
            "Accept":"application/json, text/javascript, */*; q=0.01",
            "User-Agent":"Mozilla/5.0 (iPhone; CPU iPhone OS 18_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Mobile/15E148 MicroMessenger/8.0.49(0x18003112) NetType/WIFI Language/zh_CN miniProgram/wx9b51d26a3c0cd070",
            #"Referer":"https://www.jiangdzy.com/JDTC/49A8V120/index_userInput.html?userID=ca3961a6-11f0-42d7-b0b7-ff2a2eba76c7",
            
            "X-Requested-With":"XMLHttpRequest"
        }
        data_jsczjiangdong1 = f"carNumber={chepai1}&signHead={jsczjiangdongyzm}"
        try:
            r1 = requests.post(url=url_jsczjiangdong1, headers=headers_jsczjiangdong1, data=data_jsczjiangdong1)
            #r1 = requests.get(url=url_jsczjiangdong1, headers=headers_jsczjiangdong1)
            r1.raise_for_status()
        except:
            print(f"\n请求异常：{chepai}  {ptmc} \n")
        else:
          r11 = r1.text
          #print(r11)
          dz = re.findall('(?<=lotAddress\":\").*?(?=\")',r11)
          if dz == []:
            with open(rz100, "a", encoding="utf-8") as file:
                file.write(f"{ptmc}-车牌：{chepai}=={r11}\n\n")
          else:
            dz = dz[0]
            dz1 = re.findall('(?<=lotName\":\").*?(?=\")',r11)
            if dz1 == []:
                dz1 = "未知"
            else:
                dz1 = dz1[0]
            sj = re.findall('(?<=startTime\":\").*?(?=\")',r11)
            if sj == []:
                sj = "时间未知"
            else:
                sj = sj[0]
            tl = re.findall('(?<="min\":).*?(?=\,)',r11)
            if tl == []:
                tl = "时间未知"
            else:
                # 秒数  转换?天?小时?分钟?秒
                tl = tl[0]
                tl = int(tl)#字符串 转换数字 
                # 秒数  转换?天?小时?分钟?秒
                #m, s = divmod(tl, 60)#变量秒数,秒数
                h, m = divmod(tl, 60)#转换分钟数
                d, h = divmod(h, 24)#转换天数+小时
                tl = f"{d}天{h}时{m}分"
            je = re.findall('(?<=pic\":\").*?(?=\")',r11)
            if je == []:
                je = "未知金额"
            else:
                je = je[0]
            text = f"平台：{ptmc}\n车牌：{chepai}\n地址：{dz}\n地址：{dz1}\n入场：{sj}\n停留：{tl}\n照片：{je}\n\n"
            print(text)
            检测结果 = 发送检测(text, f"{ptmc}  {chepai}  {sj}")
            if 检测结果:
                print(检测结果)
            
    
        sj10 = (int(time.mktime(time.localtime(time.time()))))#时间戳
        sj13=random.randrange(100,333)#随礼3位数
        sj13 = f"{sj10}{sj13}"  #13位时间戳组合
######       🆔江苏泰州好停车      ######
        ptmc = "1705"
        cpsl = len(chepai)#车牌数量长度
        if cpsl == 7:
            cpys = 2#蓝牌
        if cpsl == 8:
            cpys = 4#绿牌
        url_sdtzhtc1 = f"https://www.jstzczhtchome.cn/zuul/parking-wechat/applet/queryUnpaid?plateNo={chepai1}&plateColor={cpys}&page=0&size=20"
        headers_sdtzhtc1 = {
            "Host":"www.jstzczhtchome.cn",
            "Connection":"keep-alive",
            "content-type":"application/json;charset=utf-8",
            "Accept-Encoding":"gzip,compress,br,deflate",
            "User-Agent":"Mozilla/5.0 (iPhone; CPU iPhone OS 18_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Mobile/15E148 MicroMessenger/8.0.49(0x18003112) NetType/WIFI Language/zh_CN",
            #"Referer":"https://servicewechat.com/wx8322685cce6f2bd5/65/page-frame.html"
        }
        #r1 = requests.post(url=url_sdtzhtc1, headers=headers_sdtzhtc1, json=data_sdtzhtc1)
        try:
            r1 = requests.get(url=url_sdtzhtc1, headers=headers_sdtzhtc1)
            r1.raise_for_status()
        except:
            print(f"\n请求异常：{chepai}  {ptmc} \n")
        else:
          r11 = r1.text
          dz = re.findall('(?<=parkName\":\").*?(?=\")',r11)
          if dz == []:
            with open(rz100, "a", encoding="utf-8") as file:
                file.write(f"{ptmc}-车牌：{chepai}=={r11}\n\n")
          else:
            dz = dz[0]
            sj = re.findall('(?<=timeBegin\":\").*?(?=\")',r11)
            if sj == []:
                sj = "时间未知"
            else:
                sj = sj[0]
            tl = re.findall('(?<=time\":\").*?(?=\")',r11)
            if tl == []:
                tl = "时间未知"
            else:
                tl = tl[0]
            je = re.findall('(?<=timeEnd\":\").*?(?=\")',r11)
            if je == []:
                je = "未知金额"
            else:
                je = je[0]
            text = f"平台：{ptmc}\n车牌：{chepai}\n地址：{dz}\n入场：{sj}\n停留：{tl}\n离开：{je}\n\n"
            print(text)
            检测结果 = 发送检测(text, f"{ptmc}  {chepai}  {sj}")
            if 检测结果:
                print(检测结果)
            
            
        sj10 = (int(time.mktime(time.localtime(time.time())))) * 1000
        sj13=random.randrange(100,333)
        sj13 = f"{sj10}{sj13}"  #13位时间戳 
######     江苏云停物联        ######
        ptmc = "1706"
        cpsl = len(chepai)#车牌数量长度
        if cpsl == 7:
            url_yuntingwl1 = f"http://cloud.ymytb.cn:8090/back/queryParkFeeYmain?plateNum={chepai1}&coupon_id=&uuid=&park_code=1001"
        if cpsl == 8:
            url_yuntingwl1 = f"http://cloud.ymytb.cn:8090/back/queryParkFeeY?uuid=&plateNum={chepai1}&coupon_id=&parkCode=YMSJ/107P130"
        headers_yuntingwl1 = {
            "Host":"cloud.ymytb.cn:8090",
            "Content-Type":"application/json;charset=utf-8",
            "Origin":"http://road.ymytb.cn",
            "Accept-Encoding":"gzip, deflate",
            "Connection":"keep-alive",
            "Accept":"application/json, text/plain, */*",
            "User-Agent":"Mozilla/5.0 (iPhone; CPU iPhone OS 18_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Mobile/15E148 MicroMessenger/8.0.49(0x18003112) NetType/WIFI Language/zh_CN",
            "Referer":"http://road.ymytb.cn/",
            
            "Accept-Language":"zh-CN,zh-Hans;q=0.9"
        }
        data_yuntingwl1 = {
        }
        try:
            r1 = requests.post(url=url_yuntingwl1, headers=headers_yuntingwl1, json=data_yuntingwl1)
            #r1 = requests.get(url=url_yuntingwl1, headers=headers_yuntingwl1)
            r1.raise_for_status()
        except:
            print(f"\n请求异常：{chepai}  {ptmc}\n")
        else:
            r11 = r1.text
            #print(r11)
            dz = re.findall('(?<=parkname\":\").*?(?=\")',r11)
            if dz == []:
                with open(rz100, "a", encoding="utf-8") as file:
                    file.write(f"{ptmc}-车牌：{chepai}=={r11}\n\n")
            else:
                dz = dz[0]
                sj = re.findall('(?<=start_time\":\").*?(?=\")',r11)
                if sj == []:
                    sj = "未知"
                else:
                    sj = sj[0]
                tl = re.findall('(?<=time\":\").*?(?=\")',r11)
                if tl == []:
                    tl = "未知"
                else:
                    tl = tl[0]
                je = re.findall('(?<=enterPic\":\").*?(?=\")',r11)
                if je == []:
                    je = "未知"
                else:
                    je = je[0]
                text = f"平台：{ptmc}\n车牌：{chepai}\n地址：{dz}\n入场：{sj}\n停留：{tl}\n照片：{je}\n\n"
                print(text)
                检测结果 = 发送检测(text, f"{ptmc}  {chepai}  {sj}")
                if 检测结果:
                    print(检测结果)
                
        """江苏云停物联路边"""
        url_yuntingwl2 = f"http://road.ymytb.cn:8200/admin-road/api/getroadrecordandqian?number={chepai1}"
        headers_yuntingwl2 = {
            "Host":"road.ymytb.cn:8200",
            "Origin":"http://road.ymytb.cn",
            "Connection":"keep-alive",
            "Accept":"application/json, text/plain, */*",
            "User-Agent":"Mozilla/5.0 (iPhone; CPU iPhone OS 18_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Mobile/15E148 MicroMessenger/8.0.49(0x18003112) NetType/WIFI Language/zh_CN",
            "Accept-Language":"zh-CN,zh-Hans;q=0.9",
            "Referer":"http://road.ymytb.cn/",
            "Accept-Encoding":"gzip, deflate"
        }
        try:
            #r2 = requests.post(url=url_yuntingwl2, headers=headers_yuntingwl2, json=data_yuntingwl2)
            r2 = requests.get(url=url_yuntingwl2, headers=headers_yuntingwl2)
            r2.raise_for_status()
        except:
            print(f"\n请求异常：{chepai}  {ptmc}\n")
        else:
            r22 = r2.text
            #print(r22)
            dz = re.findall('(?<=parkname\":\").*?(?=\")',r22)
            if dz == []:
                with open(rz100, "a", encoding="utf-8") as file:
                    file.write(f"{ptmc}-车牌：{chepai}=={r22}\n\n")
            else:
                dz = dz[0]
                sj = re.findall('(?<=start_time\":\").*?(?=\")',r22)
                if sj == []:
                    sj = "未知"
                else:
                    sj = sj[0]
                tl = re.findall('(?<=time\":\").*?(?=\")',r22)
                if tl == []:
                    tl = "未知"
                else:
                    tl = tl[0]
                je = re.findall('(?<=enterPic\":\").*?(?=\")',r22)
                if je == []:
                    je = "未知"
                else:
                    je = je[0]
                text = f"平台：{ptmc}路边\n车牌：{chepai}\n地址：{dz}\n入场：{sj}\n停留：{tl}\n照片：{je}\n\n"
                print(text)
                检测结果 = 发送检测(text, f"{ptmc}  {chepai}  {sj}")
                if 检测结果:
                    print(检测结果)
                
                
        sj10 = (int(time.mktime(time.localtime(time.time())))) * 1000
        sj13=random.randrange(100,333)
        sj13 = f"{sj10}{sj13}"  #13位时间戳 
        """
######    江苏南京智慧         ######
        ptmc = "1707"
        url_nanjingzh1 = f"https://server.user.njqhtec.cn/order/get?userId=9d040ef3-ecb8-4cd6-9adb-9a029576ab4c&keyword={chepai1}&needPayment=true&start=0&limit=5"
        headers_nanjingzh1 = {
            "Host":"server.user.njqhtec.cn",
            "Connection":"keep-alive",
            "content-type":"application/x-www-form-urlencoded",
            "Accept-Encoding":"gzip,compress,br,deflate",
            "User-Agent":"Mozilla/5.0 (iPhone; CPU iPhone OS 18_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Mobile/15E148 MicroMessenger/8.0.49(0x18003112) NetType/WIFI Language/zh_CN",
            "Referer":"https://servicewechat.com/wx49c553ffacd0ab1b/73/page-frame.html"
        }
        try:
            #r1 = requests.post(url=url_nanjingzh1, headers=headers_nanjingzh1, json=data_nanjingzh1)
            r1 = requests.get(url=url_nanjingzh1, headers=headers_nanjingzh1)
            r1.raise_for_status()
        except:
            print(f"\n请求异常：{chepai}  {ptmc}\n")
        else:
            r11 = r1.text
            #print(r11)
            dz = re.findall('(?<=roadSectionName\":\").*?(?=\")',r11)
            if dz == []:
                with open(rz100, "a", encoding="utf-8") as file:
                    file.write(f"{ptmc}-车牌：{chepai}=={r11}\n\n")
            else:
                dz = dz[0]
                sj = re.findall('(?<=driveOutDate\":\").*?(?=\")',r11)
                if sj == []:
                    sj = "未知"
                else:
                    sj = sj[0]
                tl = re.findall('(?<=parkingTimeLabel\":\").*?(?=\")',r11)
                if tl == []:
                    tl = "未知"
                else:
                    tl = tl[0]
                je = re.findall('(?<=feeLabel\":\").*?(?=\")',r11)
                if je == []:
                    je = "未知"
                else:
                    je = je[0]
                text = f"平台：{ptmc}\n车牌：{chepai}\n地址：{dz}\n入场：{sj}\n停留：{tl}\n金额：{je}\n\n"
                print(text)
                检测结果 = 发送检测(text, f"{ptmc}  {chepai}  {sj}")
                if 检测结果:
                    print(检测结果)
                
        """
#####   江苏好泊智能400   #####
        ptmc = "1708"
        url_haobozn2 = f"http://park.4006397975.com/converge/mvcapi/v1/h5/netpay/queryFee"
        headers_haobozn2 = {
            "Host":"park.4006397975.com",
            "Accept":"*/*",
            "Accept-Language":"zh-CN,zh-Hans;q=0.9",
            "Accept-Encoding":"gzip, deflate",
            "token":"",
            "Content-Type":"application/json",
            "Origin":"http://park.4006397975.com",
            "User-Agent":"Mozilla/5.0 (iPhone; CPU iPhone OS 18_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Mobile/15E148 MicroMessenger/8.0.49(0x18003112) NetType/WIFI Language/zh_CN",
            "Connection":"keep-alive",
            "Referer":"http://park.4006397975.com/h5/pages/road-payment/road-payment?ccbUserAgent=&urlType=2",
            
        }
        data_haobozn2 = {
            "plateNo":chepai,
            "ccbUserAgent":"",
            "urlType":"2",
            "empId":"",
            "deviceCode":"",
            "paySourceType":8,
            "platformCode":"9802408354",
            "traceId":"xhdwkgjrcvsqnqdr"
        }
        try:
            r2 = requests.post(url=url_haobozn2, headers=headers_haobozn2, json=data_haobozn2)
            #r2 = requests.get(url=url_haobozn2, headers=headers_haobozn2)
            r2.raise_for_status()
        except:
            print(f"\n请求异常：{chepai}  {ptmc}\n")
        else:
            r22 = r2.text
            #print(r22)
            dz = re.findall('(?<=pname\":\").*?(?=\")',r22)
            if dz == []:
                with open(rz100, "a", encoding="utf-8") as file:
                    file.write(f"{ptmc}-车牌：{chepai}=={r22}\n\n")
            else:
                dz = dz[0]
                sj = re.findall('(?<=itime\":).*?(?=,)',r22)
                if sj == []:
                    sj = "未知"
                else:
                    sj = sj[0]
                    sj = int(sj)
                    sj1 = sj
                    sj = datetime.datetime.fromtimestamp(sj)#转换日期
                tl = re.findall('(?<=ctime\":).*?(?=,)',r22)
                if tl == []:
                    tl = "未知"
                else:
                    tl = tl[0]
                    tl = int(tl) - sj1
                    m, s = divmod(tl, 60)#变量秒数,秒数
                    h, m = divmod(m, 60)#转换分钟数
                    d, h = divmod(h, 24)#转换天数+小时
                    tl = f"{d}天{h}时{m}分{s}秒"
                je = re.findall('(?<=url\":\").*?(?=\")',r22)
                if je == []:
                    je = "未知"
                else:
                    je = je[0]
                text = f"平台：{ptmc}\n车牌：{chepai}\n地址：{dz}\n入场：{sj}\n停留：{tl}\n照片：{je}\n\n"
                print(text)
                检测结果 = 发送检测(text, f"{ptmc}  {chepai}  {sj}")
                if 检测结果:
                    print(检测结果)
                
        """
        sj10 = (int(time.mktime(time.localtime(time.time())))) * 1000
        sj13=random.randrange(100,333)
        sj13 = f"{sj10}{sj13}"  #13位时间戳 
        
######    江苏宁停车         ######
        ptmc = "1709"
        url_jsningtc1 = f"https://share.ningtingche.com/client/common/share/applet/getInParkPayment"
        headers_jsningtc1 = {
            "Host":"share.ningtingche.com",
            "Connection":"keep-alive",
            
            "session":"[object Undefined]",
            "content-type":"application/json;charset=UTF-8",
            "tnartoken":"[object Undefined]",
            "Accept-Encoding":"gzip,compress,br,deflate",
            "User-Agent":"Mozilla/5.0 (iPhone; CPU iPhone OS 18_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Mobile/15E148 MicroMessenger/8.0.49(0x18003112) NetType/WIFI Language/zh_CN",
            "Referer":"https://servicewechat.com/wx1863d8e9694e14d0/104/page-frame.html"
        }
        data_jsningtc1 = {
            "userId":0,
            "carnum":chepai,
            "comid":"200000057",
            "method":"getParkOrderByCar,getMebRoadParkingOrder,getArrearsStatus",
            "module":"app",
            "service":"Std",
            "isPage":1,
            "pageSize":20,
            "pageIndex":1,
            "miniSource":"1"
        }
        try:
            r1 = requests.post(url=url_jsningtc1, headers=headers_jsningtc1, json=data_jsningtc1)
            #r1 = requests.get(url=url_jsningtc1, headers=headers_jsningtc1)
            r1.raise_for_status()
        except:
            print(f"\n请求异常：{chepai}  {ptmc}\n")
        else:
            r11 = r1.text
            #print(r11)
            dz = re.findall('(?<=parkNameAll\":\").*?(?=\")',r11)
            if dz == []:
                with open(rz100, "a", encoding="utf-8") as file:
                    file.write(f"{ptmc}-车牌：{chepai}=={r11}\n\n")
            else:
                dz = dz[0]
                sj = re.findall('(?<=startTime\":).*?(?=,)',r11)
                if sj == []:
                    sj = "未知"
                else:
                    sj = sj[0]
                tl = re.findall('(?<=serviceTime\":\").*?(?=\")',r11)
                if tl == []:
                    tl = "未知"
                else:
                    tl = tl[0]
                    tl = int(tl)
                    m, s = divmod(tl, 60)#变量秒数,秒数
                    h, m = divmod(m, 60)#转换分钟数
                    d, h = divmod(h, 24)#转换天数+小时
                    tl = f"{d}天{h}时{m}分{s}秒"
                je = re.findall('(?<=phone\":\").*?(?=\")',r11)
                if je == []:
                    je = "未知"
                else:
                    je = je[0]
                text = f"平台：{ptmc}\n车牌：{chepai}\n地址：{dz}\n入场：{sj}\n停留：{tl}\n金额：{je}\n\n"
                print(text)
                检测结果 = 发送检测(text, f"{ptmc}  {chepai}  {sj}")
                if 检测结果:
                    print(检测结果)
                
    
        sj10 = (int(time.mktime(time.localtime(time.time())))) * 1000
        sj13=random.randrange(100,333)
        sj13 = f"{sj10}{sj13}"  #13位时间戳 
######   江苏无锡停车          ######
        ptmc = "1710"
        url_wuxitc1 = f"https://gateway.wuxipark.com/wxApi/park/mobile/cpBusiness/api/cporedersController/viewCarNo?carno={chepai1}"
        headers_wuxitc1 = {
            "Host":"gateway.wuxipark.com",
            "Authorization":江苏无锡验证码,
            "Sec-Fetch-Site":"same-site",
            "Accept-Language":"zh-CN,zh-Hans;q=0.9",
            "Accept-Encoding":"gzip, deflate, br",
            "Sec-Fetch-Mode":"cors",
            "Accept":"application/json, text/plain, */*",
            "Origin":"https://c.wuxipark.com",
            "User-Agent":"Mozilla/5.0 (iPhone; CPU iPhone OS 18_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Mobile/15E148 MicroMessenger/8.0.49(0x18003112) NetType/WIFI Language/zh_CN",
            "Connection":"keep-alive",
            "Referer":"https://c.wuxipark.com/",
            "Sec-Fetch-Dest":"empty"
        }
        try:
            #r1 = requests.post(url=url_wuxitc1, headers=headers_wuxitc1, json=data_wuxitc1)
            r1 = requests.get(url=url_wuxitc1, headers=headers_wuxitc1)
            r1.raise_for_status()
        except:
            print(f"\n请求异常：{chepai}  {ptmc}\n")
        else:
            r11 = r1.text
            #print(r11)
            if "登录异常" in r11:
                text = f"{ptmc}异常需要登录,停止运行{r11}"
                问题结果 = 发送问题(text)
                if 问题结果:
                    print(问题结果)
                sys.exit(f"{ptmc}异常需要登录,停止运行{r11}")#停止运行
            dz = re.findall('(?<=parkName\":\").*?(?=\")',r11)
            if dz == []:
                with open(rz100, "a", encoding="utf-8") as file:
                    file.write(f"{ptmc}-车牌：{chepai}=={r11}\n\n")
            else:
                dz = dz[0]
                sj = re.findall('(?<=inTime\":\").*?(?=\")',r11)
                if sj == []:
                    sj = "未知"
                else:
                    sj = sj[0]
                tl = re.findall('(?<=stopTimeTotalName\":\").*?(?=\")',r11)
                if tl == []:
                    tl = "未知"
                else:
                    tl = tl[0]
                text = f"平台：{ptmc}\n车牌：{chepai}\n地址：{dz}\n入场：{sj}\n停留：{tl}\n\n"
                print(text)
                检测结果 = 发送检测(text, f"{ptmc}  {chepai}  {sj}")
                if 检测结果:
                    print(检测结果)
                
        """
        sj10 = (int(time.mktime(time.localtime(time.time())))) * 1000
        sj13=random.randrange(100,333)
        sj13 = f"{sj10}{sj13}"  #13位时间戳 
######     江苏无锡恵小智        ######
        ptmc = "1711"
        cpsl = len(chepai)#车牌数量长度
        if cpsl == 7:
            cpys = "BLUE"#蓝牌
        if cpsl == 8:
            cpys = "GREEN"#绿牌
        url_huixiaoz1 = f"https://www.huishenginvestment.cn/mtss/app/common/weChatPay/temporary/orderSearch"
        headers_huixiaoz1 = {
            "Host":"www.huishenginvestment.cn",
            #"Cookie":"JSESSIONID=9FA515337FD1D24A86263365CD18A181.Tomcat1; Hm_lpvt_1e8c40b44d50339b568afde7003edfa7=1729668362; Hm_lvt_1e8c40b44d50339b568afde7003edfa7=1729668345; HMACCOUNT=1E28CD80C12E0ED4; 9f7ffa5708d24a66a66a53260fe1d58a=WyIxMTQ4NTE1OTQ3Il0",
            "Accept":"application/json, text/javascript, */*; q=0.01",
            "phone_number":"null",
            "X-Requested-With":"XMLHttpRequest",
            "Sec-Fetch-Site":"same-origin",
            "mtss_token":"null",
            "Accept-Language":"zh-CN,zh-Hans;q=0.9",
            "Sec-Fetch-Mode":"cors",
            "Accept-Encoding":"gzip, deflate, br",
            "Origin":"https://www.huishenginvestment.cn",
            "Referer":f"https://www.huishenginvestment.cn/mtss/app/common/weChatPay/temporary/orderSearch/{chepai1}/{cpys}",
            "User-Agent":"Mozilla/5.0 (iPhone; CPU iPhone OS 18_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Mobile/15E148 MicroMessenger/8.0.49(0x18003112) NetType/WIFI Language/zh_CN",
            
            "Connection":"keep-alive",
            "Content-Type":"application/json;charset=UTF-8",
            "Sec-Fetch-Dest":"empty",
            "user_type":"null"
        }
        data_huixiaoz1 = {
            "pageNum":1,
            "licencePlate":chepai,
            "plateColor":cpys,
            "searchType":"true"
        }
        try:
            r1 = requests.post(url=url_huixiaoz1, headers=headers_huixiaoz1, json=data_huixiaoz1)
            #r1 = requests.get(url=url_huixiaoz1, headers=headers_huixiaoz1)
            r1.raise_for_status()
        except:
            print(f"\n请求异常：{chepai}  {ptmc}\n")
        else:
            r11 = r1.text
            #print(r11)
            dz = re.findall('(?<=parkingName\":\").*?(?=\")',r11)
            if dz == []:
                with open(rz100, "a", encoding="utf-8") as file:
                    file.write(f"{ptmc}-车牌：{chepai}=={r11}\n\n")
            else:
                dz = dz[0]
                sj = re.findall('(?<=inTime\":\").*?(?=\")',r11)
                if sj == []:
                    sj = "未知"
                else:
                    sj = sj[0]
                    sj = sj.replace("T"," ")
                tl = re.findall('(?<=parkLength\":).*?(?=,)',r11)
                if tl == []:
                    tl = "未知"
                else:
                    tl = tl[0]
                    # 秒数  转换?天?小时?分钟?秒
                    tl = int(tl)#字符串 转换数字 
                    h, m = divmod(tl, 60)#转换分钟数
                    d, h = divmod(h, 24)#转换天数+小时
                    tl = f"{d}天{h}时{m}分"
                je = re.findall('(?<=inPic\":\").*?(?=\")',r11)
                if je == []:
                    je = "未知"
                else:
                    je = je[0]
                text = f"平台：{ptmc}\n车牌：{chepai}\n地址：{dz}\n入场：{sj}\n停留：{tl}\n照片：{je}\n\n"
                print(text)
                检测结果 = 发送检测(text, f"{ptmc}  {chepai}  {sj}")
                if 检测结果:
                    print(检测结果)
                
                
        sj10 = (int(time.mktime(time.localtime(time.time())))) * 1000
        sj13=random.randrange(100,333)
        sj13 = f"{sj10}{sj13}"  #13位时间戳 
######      江苏51停车       ######
        ptmc = "1712"
        url_js51tc1 = f"http://wx.51tingche.com/index.php/user/platepay_osearcbabc"
        headers_js51tc1 = {
            "Host":"wx.51tingche.com",
            "Accept":"application/json, text/javascript, */*; q=0.01",
            "X-Requested-With":"XMLHttpRequest",
            "Accept-Language":"zh-CN,zh-Hans;q=0.9",
            "Accept-Encoding":"gzip, deflate",
            "Content-Type":"application/x-www-form-urlencoded; charset=UTF-8",
            "Origin":"http://wx.51tingche.com",
            "User-Agent":"Mozilla/5.0 (iPhone; CPU iPhone OS 18_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Mobile/15E148 MicroMessenger/8.0.49(0x18003112) NetType/WIFI Language/zh_CN",
            "Connection":"keep-alive",
            "Referer":"http://wx.51tingche.com/index.php/user/platepay",
            
            #"Cookie":"PHPSESSID=bibn9te3js98jm90mgr6bn67f2"
        }
        data_js51tc1 = f"dataForm=%7B%22LICENSE_PLATE_NO%22%3A%22{chepai1}%22%7D"
 
        try:
            r1 = requests.post(url=url_js51tc1, headers=headers_js51tc1, data=data_js51tc1)
            #r1 = requests.get(url=url_js51tc1, headers=headers_js51tc1)
            r1.raise_for_status()
        except:
            print(f"\n请求异常：{chepai}  {ptmc}\n")
        else:
            r11 = r1.text
            #print(r11)
            dz = re.findall('(?<=url\":\").*?(?=\")',r11)
            if dz == []:
                with open(rz100, "a", encoding="utf-8") as file:
                    file.write(f"{ptmc}-车牌：{chepai}=={r11}\n\n")
            else:
                dz = dz[0]
                dz = dz.replace("\/","/")
                try:
                    r2 = requests.get(url=dz, headers=headers_js51tc1)
                    r2.raise_for_status()
                except:
                    print(f"\n请求异常：{chepai}  {ptmc}\n")
                else:
                    r22 = r2.text
                    dz1 = re.findall('(?<=dd>).*?(?=<)',r22)
                    dz = dz1[0]
                    sj = dz1[2]
                    text = f"平台：{ptmc}\n车牌：{chepai}\n地址：{dz}\n入场：{sj}\n\n"
                    print(text)
                    检测结果 = 发送检测(text, f"{ptmc}  {chepai}  {sj}")
                    if 检测结果:
                        print(检测结果)
######       江苏无锡云停物联      ######
        ptmc = "1713"
        随机ID = ''.join(random.choice("0123456789abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ") for _ in range(13))
        cpsl = len(chepai)#车牌数量长度
        if cpsl == 7:
            cpys = '1001'#蓝牌
        if cpsl == 8:
            cpys = 'YMSJ/101P183'#绿牌
        url_江苏无锡云停物联 = f"http://cloud.ymytb.cn:8090/back/queryParkFeeY?uuid=oZZEcwx_Ak0SqE-{随机ID}&plateNum={chepai1}&coupon_id=&parkCode={cpys}"
        headers_江苏无锡云停物联 = {
            "Host":"cloud.ymytb.cn:8090",
            "Content-Type":"application/json;charset=utf-8",
            "Origin":"http://road.ymytb.cn",
            "Accept-Encoding":"gzip, deflate",
            "Connection":"keep-alive",
            "Accept":"application/json, text/plain, */*",
            "User-Agent":uatou[random.randrange(0,585)].strip(),
            "Referer":"http://road.ymytb.cn/",
            
            "Accept-Language":"zh-CN,zh-Hans;q=0.9"
        }
        data_江苏无锡云停物联 = {
            
        }
        try:
            r = requests.post(url=url_江苏无锡云停物联, headers=headers_江苏无锡云停物联, json=data_江苏无锡云停物联)
            #r = requests.get(url=url_江苏无锡云停物联, headers=headers_江苏无锡云停物联)
            r.raise_for_status()
        except:
            print(f"\n请求异常：江苏无锡云停物联")#{chepai}  {ptmc}\n")
        else:
            r = r.text
            #print(f"江苏无锡云停物联\n{r}")
            with open(rz100, "a", encoding="utf-8") as file:
                file.write(f"{ptmc}-车牌：{chepai}=={r}\n\n")
            dz = re.findall('(?<=parkName\":\").*?(?=\")',r)
            if dz != []:
                sj = re.findall('(?<=enterTime\":\").*?(?=\")',r)
                zp = re.findall('(?<=enterPic\":\").*?(?=\")',r)
                tl = re.findall('(?<=useTime\":).*?(?=,)',r)
                地址 = dz[0] if dz != [] else "未知"
                时间 = sj[0] if sj != [] else "未知"
                照片 = zp[0] if zp != [] else "未知"
                停留 = tl[0] if tl != [] else 1
                # 秒数  转换?天?小时?分钟?秒
                分, 秒 = divmod(int(停留), 60)#变量秒数,秒数
                时, 分 = divmod(分, 60)#转换分钟数
                天, 时 = divmod(时, 24)#转换天数+小时
                停留 = f"{天}天{时}时{分}分{秒}秒"
                text = f"平台：{ptmc}\n车牌：{chepai}\n地址：江苏无锡-{地址}\n入场：{时间}\n停留：{停留}\n照片：{照片}\n全部记录：\n{全部}\n"#"
                print(text)
                检测结果 = 发送检测(text, f"{ptmc}  {chepai}  {时间}")
                if 检测结果:
                    print(检测结果)
        url_江苏无锡云停物联 = f"http://road.ymytb.cn:8200/admin-road/api/getroadrecordandqian?number={chepai1}"
        headers_江苏无锡云停物联 = {
            "Host":"road.ymytb.cn:8200",
            "Origin":"http://road.ymytb.cn",
            "Connection":"keep-alive",
            "Accept":"application/json, text/plain, */*",
            "User-Agent":uatou[random.randrange(0,585)].strip(),
            "Accept-Language":"zh-CN,zh-Hans;q=0.9",
            "Referer":"http://road.ymytb.cn/",
            "Accept-Encoding":"gzip, deflate"
        }
        try:
            #r = requests.post(url=url_江苏无锡云停物联, headers=headers_江苏无锡云停物联, json=data_江苏无锡云停物联)
            r = requests.get(url=url_江苏无锡云停物联, headers=headers_江苏无锡云停物联)
            r.raise_for_status()
        except:
            print(f"\n请求异常：江苏无锡云停物联")#{chepai}  {ptmc}\n")
        else:
            r = r.text
            #print(f"江苏无锡云停物联\n{r}")
            with open(rz100, "a", encoding="utf-8") as file:
                file.write(f"{ptmc}-车牌：{chepai}=={r}\n\n")
            dz = re.findall('(?<=name\":\").*?(?=\")',r)
            if dz != []:
                sj = re.findall('(?<=start_time\":\").*?(?=\")',r)
                lk = re.findall('(?<=end_time\":\").*?(?=\")',r)
                tl = re.findall('(?<="time\":\").*?(?=\")',r)
                全部= ''
                if len(dz) >= 2:
                    if len(dz) == len(sj) == len(lk) == len(tl):
                        for i in range(len(dz)):
                            全部 = f'{全部}地址：{dz[i]}\n入场：{sj[i]}\n离开：{lk[i]}\n停留：{tl[i]}\n'
                    else:
                        for i in range(len(dz) - 1):
                            全部 = f'{全部}地址：{dz[i]}\n入场：{sj[i]}\n离开：{lk[i]}\n停留：{tl[i]}\n'
                地址 = dz[0] if dz != [] else "未知"
                时间 = sj[0] if sj != [] else "未知"
                离开 = lk[0] if lk != [] else "未知"
                停留 = tl[0] if tl != [] else 1
                text = f"平台：{ptmc}-路边历史\n车牌：{chepai}\n地址：江苏无锡-{地址}\n入场：{时间}\n离开：{离开}\n停留：{停留}\n\n全部记录：\n{全部}\n"
                print(text)
                检测结果 = 发送检测(text, f"{ptmc}  {chepai}  {时间}")
                if 检测结果:
                    print(检测结果)
    print(f"第17 江苏1-13{xhcs}遍运行结束,等待{xhjg}秒继续")
    time.sleep(xhjg)
  print(f"第17 江苏1-13结束")

def xc18():
  
  xhcs = 0   #循环次数
  xhjg = xhjg1 * 60#设置分钟数
  for i in range(xhzs):  #循环次数设置
    xhcs = xhcs + 1
    for chepai in 列表车牌:
        chepai1 = urllib.parse.quote(chepai)
        #a=random.randrange(1,3)
        #time.sleep(a)#强制等待
        with open(TZrz0, "r", encoding="utf-8") as tzrz:
            tzrz = tzrz.readlines()[-1].strip()
            if tzrz == "停止":
                sys.exit()#停止运行
            while tzrz == "暂停":
                time.sleep(60)
                with open(TZrz0, "r", encoding="utf-8") as tzrz:
                    tzrz = tzrz.readlines()[-1].strip()
        a=random.randrange(1,3)
        #print(f"等待{a}秒")
        time.sleep(a)#随机等待1-3秒一个
        sj10 = (int(time.mktime(time.localtime(time.time()))))#时间戳
        sj13=random.randrange(100,333)#随礼3位数
        sj13 = f"{sj10}{sj13}"  #13位时间戳组合
######      福建漳州智慧       ######
        ptmc = "1801"
        url_zhangzhoutc1 = f"https://zhtc.zzzhtc.com/zhtc/edms-parking-web/queryParkFee"
        headers_zhangzhoutc1 = {
            "Host":"zhtc.zzzhtc.com",
            "Connection":"keep-alive",
            
            #"X-APP-ID":"wxe36a7ac6e8dedd4d",
            "X-Access-Token":zhangzhoutcyzm,
            "Tenant-Id":"12",
            "content-type":"application/json",
            "Accept-Encoding":"gzip,compress,br,deflate",
            "User-Agent":"Mozilla/5.0 (iPhone; CPU iPhone OS 18_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Mobile/15E148 MicroMessenger/8.0.49(0x18003112) NetType/WIFI Language/zh_CN",
            "Referer":"https://servicewechat.com/wxe36a7ac6e8dedd4d/73/page-frame.html"
        }
        data_zhangzhoutc1 = {
            "plateNum":chepai
        }
        try:
            r1 = requests.post(url=url_zhangzhoutc1, headers=headers_zhangzhoutc1, json=data_zhangzhoutc1)
            r1.raise_for_status()
        except:
            print(f"\n请求异常：{chepai}  {ptmc} \n")
        else:
          r11 = r1.text
          #print(r11)
          dz = re.findall('(?<=parkName\":\").*?(?=\")',r11)
          if dz == []:
            with open(rz100, "a", encoding="utf-8") as file:
                file.write(f"{ptmc}-车牌：{chepai}=={r11}\n\n")
          else:
            dz = dz[0]
            sj = re.findall('(?<=inTime\":\").*?(?=\")',r11)
            if sj == []:
                sj = "时间未知"
            else:
                sj = sj[0]
            tl = re.findall('(?<=parkTime\":).*?(?=\,)',r11)
            if tl == []:
                tl = "时间未知"
            else:
                # 秒数  转换?天?小时?分钟?秒
                tl = tl[0]
                tl = int(tl)#字符串 转换数字 
                # 秒数  转换?天?小时?分钟?秒
                m, s = divmod(tl, 60)#变量秒数,秒数
                h, m = divmod(m, 60)#转换分钟数
                d, h = divmod(h, 24)#转换天数+小时
                tl = f"{d}天{h}时{m}分{s}秒"
            je = re.findall('(?<=waitPay\":\").*?(?=\")',r11)
            if je == []:
                je = "未知金额"
            else:
                je = je[0]
            text = f"平台：{ptmc}\n车牌：{chepai}\n地址：{dz}\n入场：{sj}\n停留：{tl}\n金额：{je}\n\n"
            print(text)
            检测结果 = 发送检测(text, f"{ptmc}  {chepai}  {sj}")
            if 检测结果:
                print(检测结果)
            
    print(f"第18 福建{xhcs}遍运行结束,等待{xhjg}秒继续")
    time.sleep(xhjg)
  print(f"第18 福建结束")
def xc19():
  
  xhcs = 0   #循环次数
  xhjg = xhjg1 * 60#设置分钟数
  for i in range(xhzs):  #循环次数设置
    xhcs = xhcs + 1
    for chepai in 列表车牌:
        chepai1 = urllib.parse.quote(chepai)
        #a=random.randrange(1,3)
        #time.sleep(a)#强制等待
        with open(TZrz0, "r", encoding="utf-8") as tzrz:
            tzrz = tzrz.readlines()[-1].strip()
            if tzrz == "停止":
                sys.exit()#停止运行
            while tzrz == "暂停":
                time.sleep(60)
                with open(TZrz0, "r", encoding="utf-8") as tzrz:
                    tzrz = tzrz.readlines()[-1].strip()
        sj0 = (int(time.mktime(time.localtime(time.time()))))
        #sj13=random.randrange(100,333)
        #sj0 = f"{sj0}{sj13}"  #13位时间戳
######      智泊好停车       ######
        ptmc = "1901"
        #zbhtcyzm = "799b5af832fc4967874e4166a7e1a5e648"
        url_zbhtc1 = f"https://gw.innotek-co.com/v1/park/cloud/co/gw"
        headers_zbhtc1 = {
            "Host":"gw.innotek-co.com",
            "Connection":"keep-alive",
            
            "visitorId":"v_mje6sr75wpd",
            #"Authorization":zbhtcyzm,
            "content-type":"application/json",
            "Accept-Encoding":"gzip,compress,br,deflate",
            "User-Agent":"Mozilla/5.0 (iPhone; CPU iPhone OS 17_3 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Mobile/15E148 MicroMessenger/8.0.49(0x18003137) NetType/WIFI Language/zh_CN",
            "Referer":"https://servicewechat.com/wx4b33ff49644c3c64/25/page-frame.html"
        }
        id5 = f'\"pageNo\":1,\"vehicleList\":'
        id6 = f'\"arrearsAmount\":3200,\"plateNo\":\"{chepai}\",\"disPlayType\":\"ARREARS\",\"arrearsTimes\":2,\"plateColor\":\"BLUE\"'
        id7 = f',\"pageSize\":10'
        id1 = '{'
        id2 = '}'
        id3 = '['
        id4 = ']'
        iid = f'{id1}{id5}{id3}{id1}{id6}{id2}{id4}{id7}{id2}'
        data_zbhtc1 = {
            "bizReqData":iid,
            "operation":"8838.app.parkcloud.trade.parkRoadRecord.search",
            "partnerNo":"8888888118",
            "appCode":"2021018888888622",
            "source":"WX_LITE",
            "timestamp":"1721739888277",
            "sign":"3f9909111dbf2d31f7c836a015543497"
        }
        try:
            r1 = requests.post(url=url_zbhtc1, headers=headers_zbhtc1, json=data_zbhtc1)
            #r1 = requests.get(url=url_zbhtc1, headers=headers_zbhtc1)
            r1.raise_for_status()
        except:
            print(f"\n请求异常：{chepai}  {ptmc} \n")
        else:
          r11 = r1.text
          #print(r11)
          dz = re.findall('(?<=id\":\").*?(?=\")',r11)
          if dz == []:
            with open(rz100, "a", encoding="utf-8") as file:
                file.write(f"{ptmc}-车牌：{chepai}=={r11}\n\n")
          else:
            dz = dz[0]
            url_zbhtc2 = f"https://gw.innotek-co.com/v1/park/cloud/co/gw"
            headers_zbhtc2 = {
                "Host":"gw.innotek-co.com",
                "Connection":"keep-alive",
                
                "visitorId":"v_mje6sr75wpd",
                #"Authorization":"799b5af832fc4967874e4166a7e1a5e648",
                "content-type":"application/json",
                "Accept-Encoding":"gzip,compress,br,deflate",
                "User-Agent":"Mozilla/5.0 (iPhone; CPU iPhone OS 17_3 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Mobile/15E148 MicroMessenger/8.0.49(0x18003137) NetType/WIFI Language/zh_CN",
                "Referer":"https://servicewechat.com/wx4b33ff49644c3c64/25/page-frame.html"
            }
            #print("1901",dz)
            #dz = int(dz)#字符串 转换数字 
            id = f'\"id\":\"{dz}\",\"instId\":\"101003\",\"groupId\":\"101\"'
            id1 = '{'
            id2 = '}'
            bizReqData = f"{id1}{id}{id2}"
            data_zbhtc2 = {
                "bizReqData":f'{bizReqData}',
                "operation":"8838.app.parkcloud.trade.parkRoadRecord.detail",
                "partnerNo":"8888888118",
                "appCode":"2021018888888622",
                "source":"WX_LITE",
                "timestamp":"1721740252199",
                "sign":"9bfba51f3f5849d9c28c2a9dfccab461"
            }
            try:
                r2 = requests.post(url=url_zbhtc2, headers=headers_zbhtc2, json=data_zbhtc2)
                #r2 = requests.get(url=url_zbhtc2, headers=headers_zbhtc2)
                r2.raise_for_status()
            except:
                print(f"\n请求异常：{chepai}  {ptmc}\n")
            else:
              r22 = r2.text
              #print(r22)
              dz = re.findall('(?<=address\":\").*?(?=\")',r22)
              if dz == []:
                print
              else:
                dz = dz[0]
              jd = re.findall('(?<=longitude\":).*?(?=\,)',r22)
              wd = re.findall('(?<=latitude\":).*?(?=\,)',r22)
              if jd == []:
                print
              else:
                jd = jd[0]
              if wd == []:
                print
              else:
                wd = wd[0]
              sj = re.findall('(?<=arriveDatetime\":\").*?(?=\")',r11)
              if sj == []:
                sj = "时间未知"
              else:
                sj = sj[0]
              text = f"平台：{ptmc}\n车牌：{chepai}\n地址：{dz}\n入场：{sj}\n经纬度：https://uri.amap.com/marker?markers={jd},{wd}&src=uriapi&innersrc=uriapi\n\n"
              print(text)
              检测结果 = 发送检测(text, f"{ptmc}  {chepai}  {sj}")
              if 检测结果:
                  print(检测结果)
              
        """
        sj10 = (int(time.mktime(time.localtime(time.time()))))#时间戳
        sj13=random.randrange(100,333)#随礼3位数
        sj13 = f"{sj10}{sj13}"  #13位时间戳组合
######    任意停车         ######
        ptmc = "1902"
        dqsj = time.strftime('%Y-%m-%d %H:%M:%S',time.localtime(time.time()))
        #print(dqsj)
        url_renyitc1 = f"https://api.zoeeasy.com/api/order/queryPay"
        headers_renyitc1 = {
            "Host":"api.zoeeasy.com",
            "Connection":"keep-alive",
            
            #"sign":"t7jbSkOv1bX6upnqnGy2Kgs3LhGDTeKX3kjSTgigLEiFb7JFO2Eo/QWBHlwlb3d0/0Y5gq0IuZpqOsJSRY+8sw==",
            #"timestamp":"1726804228",
            "content-type":"application/json",
            "Authorization":renyitcyzm,
            "ClientType":"miniProgram",
            "Accept-Encoding":"gzip,compress,br,deflate",
            "User-Agent":"Mozilla/5.0 (iPhone; CPU iPhone OS 18_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Mobile/15E148 MicroMessenger/8.0.49(0x18003112) NetType/WIFI Language/zh_CN",
            "Referer":"https://servicewechat.com/wxeec1af7e2251f967/165/page-frame.html"
        }
        data_renyitc1 = {
            "FirstQuery":"true",
            "PlateColor":"null",
            "PlateNumber":chepai,
            "chooseArrOrderId":[],
            "payType":"notPay",
            "timeStamp":dqsj
        }
        try:
            r1 = requests.post(url=url_renyitc1, headers=headers_renyitc1, json=data_renyitc1)
            #r1 = requests.get(url=url_renyitc1, headers=headers_renyitc1)
            r1.raise_for_status()
        except:
            print(f"\n请求异常：{chepai}  {ptmc} \n")
        else:
          r11 = r1.text
          r11 = r11.encode().decode('unicode_escape')
          #print(r11)
          dz = re.findall('(?<=Name\": ").*?(?=\")',r11)
          if dz == []:
            with open(rz100, "a", encoding="utf-8") as file:
                file.write(f"{ptmc}-车牌：{chepai}=={r11}\n\n")
          else:
            dz = dz[0]
            dz1 = re.findall('(?<=Address\": ").*?(?=\")',r11)
            if dz1 == []:
                dz1 = "未知"
            else:
                dz1 = dz1[0]
            sj = re.findall('(?<=CameAt\": ").*?(?=\")',r11)
            if sj == []:
                sj = "时间未知"
            else:
                sj = sj[0]
            tl = re.findall('(?<=ParkSpanStr\": ").*?(?=\")',r11)
            if tl == []:
                tl = "时间未知"
            else:
                tl = tl[0]
            je = re.findall('(?<=MoneyValueToPay\": ).*?(?=\,)',r11)
            if je == []:
                je = "未知金额"
            else:
                je = je[0]
            zp = re.findall('(?<=PassInFullImage\": ").*?(?=\")',r11)
            if zp == []:
                zp = "未知"
            else:
                zp = zp[0]
            jd = re.findall('(?<=Longitude\": ).*?(?=\,)',r11)
            wd = re.findall('(?<=Latitude\": ).*?(?=\,)',r11)
            if jd == []:
                jd = "未知"
            else:
                jd = jd[0]
            if wd == []:
                wd = "未知"
            else:
                wd = wd[0]
            text = f"平台：{ptmc}\n车牌：{chepai}\n地址：{dz}\n地址：{dz1}\n入场：{sj}\n停留：{tl}\n金额：{je}\n照片：{zp}\n经纬度：{jd},{wd}\n\n"
            print(text)
            检测结果 = 发送检测(text, f"{ptmc}  {chepai}  {sj}")
            if 检测结果:
                print(检测结果)
            
        """
        sj10 = (int(time.mktime(time.localtime(time.time()))))#时间戳
        sj13=random.randrange(100,333)#随礼3位数
        sj13 = f"{sj10}{sj13}"  #13位时间戳组合
######     喜鹊云停车        ######
        ptmc = "1903"
        url_xiqueytc1 = f"https://door.xiquepark.net/prod-api/pay/mini/order/onSiteOrderInfo"
        headers_xiqueytc1 = {
            "Host":"door.xiquepark.net",
            "Connection":"keep-alive",
            
            "Platform":"park_miniprogram",
            "TimeStamp":sj13,
            "Authorization":xiqueytcyzm,
            "content-type":"application/json",
            "Accept-Encoding":"gzip,compress,br,deflate",
            "User-Agent":"Mozilla/5.0 (iPhone; CPU iPhone OS 18_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Mobile/15E148 MicroMessenger/8.0.49(0x18003112) NetType/WIFI Language/zh_CN",
            "Referer":"https://servicewechat.com/wxdd441026a52b7c80/160/page-frame.html"
        }
        data_xiqueytc1 = {
            "plate":chepai,
            "couponReceiveId":"",
            "garageId":""
        }
        try:
            r1 = requests.post(url=url_xiqueytc1, headers=headers_xiqueytc1, json=data_xiqueytc1)
            #r1 = requests.get(url=url_xiqueytc1, headers=headers_xiqueytc1)
            r1.raise_for_status()
        except:
            print(f"\n请求异常：{chepai}  {ptmc} \n")
        else:
          r11 = r1.text
          #print(r11)
          dz = re.findall('(?<=parkName\":\").*?(?=\")',r11)
          if dz == []:
              with open(rz100, "a", encoding="utf-8") as file:
                  file.write(f"{ptmc}-车牌：{chepai}=={r11}\n\n")
          else:
            dz = dz[0]
            sj = re.findall('(?<=inTime\":\").*?(?=\")',r11)
            if sj == []:
                sj = "时间未知"
            else:
                sj = sj[0]
            tl = re.findall('(?<=parkingTime\":).*?(?=\,)',r11)
            if tl == []:
                tl = "时间未知"
            else:
                # 秒数  转换?天?小时?分钟?秒
                tl = tl[0]
                tl = int(tl)#字符串 转换数字 
                # 秒数  转换?天?小时?分钟?秒
                m, s = divmod(tl, 60)#变量秒数,秒数
                h, m = divmod(m, 60)#转换分钟数
                d, h = divmod(h, 24)#转换天数+小时
                tl = f"{d}天{h}时{m}分{s}秒"
            je = re.findall('(?<=parkId\":).*?(?=\,)',r11)
            if je == []:
                je = "735"
            else:
                je = je[0]
            url_xiqueytc2 = f"https://door.xiquepark.net/prod-api/park/mini/getParkInfo?parkId={je}"
            headers_xiqueytc2 = {
                "Host":"door.xiquepark.net",
                "Connection":"keep-alive",
                "Platform":"park_miniprogram",
                "TimeStamp":sj13,
                "Authorization":xiqueytcyzm,
                "content-type":"application/json",
                "Accept-Encoding":"gzip,compress,br,deflate",
                "User-Agent":"Mozilla/5.0 (iPhone; CPU iPhone OS 18_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Mobile/15E148 MicroMessenger/8.0.49(0x18003112) NetType/WIFI Language/zh_CN",
                #"Referer":"https://servicewechat.com/wxdd441026a52b7c80/160/page-frame.html",
            }
            #r2 = requests.post(url=url_xiqueytc2, headers=headers_xiqueytc2, json=data_xiqueytc2)
            try:
                r2 = requests.get(url=url_xiqueytc2, headers=headers_xiqueytc2)
                r2.raise_for_status()
            except:
                print(f"\n请求异常：{chepai}  {ptmc}\n")
            else:
              r22 = r2.text
              dz1 = re.findall('(?<=address\":\").*?(?=\")',r22)
              if dz1 == []:
                dz1 = "未知"
              else:
                dz1 = dz1[0]
              jd = re.findall('(?<=positionX\":).*?(?=\,)',r22)
              wd = re.findall('(?<=positionY\":).*?(?=\,)',r22)
              if jd == []:
                jd = "未知"
              else:
                  jd = jd[0]
              if wd == []:
                  wd = "未知"
              else:
                wd = wd[0]
              sjh = re.findall('(?<=servicePhone\":\").*?(?=\")',r22)
              if sjh == []:
                sjh = "未知"
              else:
                sjh = sjh[0]
              text = f"平台：{ptmc}\n车牌：{chepai}\n地址：{dz}\n地址：{dz1}\n入场：{sj}\n停留：{tl}\n金额：{je}\n手机：{sjh}\n经纬度：https://uri.amap.com/marker?markers={jd},{wd}&src=uriapi&innersrc=uriapi\n\n"
              print(text)
              检测结果 = 发送检测(text, f"{ptmc}  {chepai}  {sj}")
              if 检测结果:
                  print(检测结果)
              

        sj10 = (int(time.mktime(time.localtime(time.time()))))#时间戳
        sj13=random.randrange(100,333)#随礼3位数
        sj13 = f"{sj10}{sj13}"  #13位时间戳组合
######     温州智慧城市        ######
        ptmc = "1904"
        url_wzzhtc1 = f"https://public.hkportal.wzzhtc.cn/api/charge/v2/api/parkOrders/msp/plateNo?plateNo={chepai1}&plateColor=&dealerId=103&isHK=0"
        headers_wzzhtc1 = {
            "Host":"public.hkportal.wzzhtc.cn",
            "Authorization":"",
            "Sec-Fetch-Site":"same-origin",
            "Accept-Language":"zh-CN,zh-Hans;q=0.9",
            "Accept-Encoding":"gzip, deflate, br",
            "Sec-Fetch-Mode":"cors",
            "Accept":"application/json, text/plain, */*",
            "ClientType":"2",
            "User-Agent":"Mozilla/5.0 (iPhone; CPU iPhone OS 18_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Mobile/15E148 MicroMessenger/8.0.49(0x18003112) NetType/WIFI Language/zh_CN",
            #"Referer":"https://public.hkportal.wzzhtc.cn/",
            "CustomPayload":wzzhyzm,
            "Connection":"keep-alive",
            "Sec-Fetch-Dest":"empty"
        }
        #r1 = requests.post(url=url_wzzhtc1, headers=headers_wzzhtc1, json=data_wzzhtc1)
        try:
            r1 = requests.get(url=url_wzzhtc1, headers=headers_wzzhtc1)
            r1.raise_for_status()
        except:
            print(f"\n请求异常：{chepai}  {ptmc} \n")
        else:
          r11 = r1.text
        #print(r11)
          dz = re.findall('(?<=parkId\":).*?(?=\,)',r11)
          if dz == []:
              print
          else:
            dz = dz[0]
            if dz == "null":
                with open(rz100, "a", encoding="utf-8") as file:
                    file.write(f"{ptmc}-车牌：{chepai}=={r11}\n\n")
            else:
              dz1 = re.findall('(?<=uniqueId\":\").*?(?=\")',r11)
              if dz1 == []:
                dz1 = "0EDE41B79176CC173646798BE"
              else:
                dz1 = dz1[0]
              url_wzzhtc2 = f"https://public.hkportal.wzzhtc.cn/api/charge/v2/api/parkOrders/msp/detail"
              headers_wzzhtc2 = {
                "Host":"public.hkportal.wzzhtc.cn",
                "Accept":"application/json, text/plain, */*",
                "Authorization":"",
                "Sec-Fetch-Site":"same-origin",
                "Accept-Language":"zh-CN,zh-Hans;q=0.9",
                "Accept-Encoding":"gzip, deflate, br",
                "Sec-Fetch-Mode":"cors",
                "Content-Type":"application/json",
                "Origin":"https://public.hkportal.wzzhtc.cn",
                "ClientType":"2",
                "User-Agent":"Mozilla/5.0 (iPhone; CPU iPhone OS 18_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Mobile/15E148 MicroMessenger/8.0.49(0x18003112) NetType/WIFI Language/zh_CN",
                "Referer":"https://public.hkportal.wzzhtc.cn/",
                "CustomPayload":wzzhyzm,
                
                "Sec-Fetch-Dest":"empty",
                "Connection":"keep-alive"
              }
              data_wzzhtc2 = {
                "uniqueId":dz1,
                "parkId":dz,
                "dealerId":"103",
                "couponCodes":[],
                "isUseCoupon":1
              }
              try:
                  r2 = requests.post(url=url_wzzhtc2, headers=headers_wzzhtc2, json=data_wzzhtc2)
                  #r2 = requests.get(url=url_wzzhtc2, headers=headers_wzzhtc2)
                  r2.raise_for_status()
              except:
                  print(f"\n请求异常：{chepai}  {ptmc}\n")
              else:
                r22 = r2.text
                #print(r22)
                dz = re.findall('(?<=parkName\":\").*?(?=\")',r22)
                if dz == []:
                    dz = "未知"
                else:
                    dz = dz[0]
                dz1 = re.findall('(?<=parkAddr\":\").*?(?=\")',r22)
                if dz1 == []:
                    dz1 = "未知"
                else:
                    dz1 = dz1[0]
                sj = re.findall('(?<=parkStartTime\":\").*?(?=\")',r22)
                if sj == []:
                    sj = "时间未知"
                else:
                    sj = sj[0]
                tl = re.findall('(?<=parkTimeText\":\").*?(?=\")',r22)
                je = re.findall('(?<=feeErrorText\":\").*?(?=\")',r22)
                if tl == []:
                    tl = "时间未知"
                else:
                    tl = tl[0]
                if je == []:
                    je = "未知金额"
                else:
                  je = je[0]
                text = f"平台：{ptmc}\n车牌：{chepai}\n地址：{dz}\n地址：{dz1}\n入场：{sj}\n停留：{tl}\n金额：{je}\\n"
                print(text)
                检测结果 = 发送检测(text, f"{ptmc}  {chepai}  {sj}")
                if 检测结果:
                    print(检测结果)
######       浙江深度数字云      ######
        ptmc = "1905"
        url_浙江深度数字云 = f"https://www.sealion360.com/prod-api/park/pay/getPayOrder?plateNumber={chepai1}"
        headers_浙江深度数字云 = {
            "Host":"www.sealion360.com",
            "Connection":"keep-alive",
            "Accept":"application/json",
            "content-type":"application/json; charset=UTF-8",
            "X-Requested-With":"XMLHttpRequest",
            "Accept-Encoding":"gzip,compress,br,deflate",
            "User-Agent":uatou[random.randrange(0,585)].strip(),
            "Referer":"https://servicewechat.com/wx751cd8526a2c66cb/6/page-frame.html"
        }
        try:
            #r = requests.post(url=url_浙江深度数字云, headers=headers_浙江深度数字云, json=data_浙江深度数字云)
            r = requests.get(url=url_浙江深度数字云, headers=headers_浙江深度数字云)
            r.raise_for_status()
        except:
            print(f"\n请求异常：浙江深度数字云")#{chepai}  {ptmc}\n")
        else:
            r = r.text
            #print(f"浙江深度数字云\n{r}")
            with open(rz100, "a", encoding="utf-8") as file:
                file.write(f"{ptmc}-车牌：{chepai}=={r}\n\n")
            dz = re.findall('(?<=parkName\":\").*?(?=\")',r)
            if dz != []:
                sj = re.findall('(?<=inTime\":\").*?(?=\")',r)
                tl = re.findall('(?<=parkingLongTime\":\").*?(?=\")',r)
                地址 = dz[0] if dz != [] else "未知"
                时间 = sj[0] if sj != [] else "未知"
                停留 = tl[0] if tl != [] else "未知"
                text = f"平台：{ptmc}\n车牌：{chepai}\n地址：{地址}\n入场：{时间}\n停留：{停留}\n\n"
                print(text)
                检测结果 = 发送检测(text, f"{ptmc}  {chepai}  {时间}")
                if 检测结果:
                    print(检测结果)
######      浙江云识智慧       ######
        ptmc = "1906"
        url_浙江云识智慧 = f"https://www.yunparking.cloud/api/wxQueryOrder/?plateNo={chepai1}&openId="
        headers_浙江云识智慧 = {
            "Host":"www.yunparking.cloud",
            "X-Requested-With":"XMLHttpRequest",
            "Sec-Fetch-Site":"same-origin",
            "Accept-Language":"zh-CN,zh-Hans;q=0.9",
            "Accept-Encoding":"gzip, deflate, br",
            "Sec-Fetch-Mode":"cors",
            "Accept":"*/*",
            "User-Agent":uatou[random.randrange(0,585)].strip(),
            "Connection":"keep-alive",
            "Referer":"https://www.yunparking.cloud/mobile/api/wxQueryPlateNo?code=061sgKkl2xv1Re4S3Okl2H8AxL2sgKkQ&state=STATE",
            "X-CSRF-Token":"",
            "Sec-Fetch-Dest":"empty"
        }
        try:
            #r = requests.post(url=url_浙江云识智慧, headers=headers_浙江云识智慧, json=data_浙江云识智慧)
            r = requests.get(url=url_浙江云识智慧, headers=headers_浙江云识智慧)
            r.raise_for_status()
        except:
            print(f"\n请求异常：浙江云识智慧")#{chepai}  {ptmc}\n")
        else:
            r = r.text
            #print(f"浙江云识智慧\n{r}")
            with open(rz100, "a", encoding="utf-8") as file:
                file.write(f"{ptmc}-车牌：{chepai}=={r}\n\n")
            dz = re.findall('(?<=url\":\").*?(?=\")',r)
            if dz != []:
                dz = dz[0].replace('\\','')
                url_浙江云识智慧 = f"https://www.yunparking.cloud{dz}"
                headers_浙江云识智慧 = {
                    "Host":"www.yunparking.cloud",
                    "Sec-Fetch-Site":"same-origin",
                    "Accept-Encoding":"gzip, deflate, br",
                    "Connection":"keep-alive",
                    "Sec-Fetch-Mode":"navigate",
                    "Accept":"text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
                    "User-Agent":uatou[random.randrange(0,585)].strip(),
                    "Referer":"https://www.yunparking.cloud/mobile/api/wxQueryPlateNo",
                    "Sec-Fetch-Dest":"document",
                    "Accept-Language":"zh-CN,zh-Hans;q=0.9"
                }
                try:
                    #r = requests.post(url=url_浙江云识智慧, headers=headers_浙江云识智慧, json=data_浙江云识智慧)
                    r = requests.get(url=url_浙江云识智慧, headers=headers_浙江云识智慧)
                    r.raise_for_status()
                except:
                    print(f"\n请求异常：浙江云识智慧")#{chepai}  {ptmc}\n")
                else:
                    r = r.text
                    r = r.encode().decode('unicode_escape')
                sj = re.findall('(?<=inPassTime = ").*?(?=\")',r)
                dz = re.findall('(?<=fieldName = ").*?(?=\")',r)
                地址 = dz[0] if dz != [] else "未知"
                时间 = sj[0] if sj != [] else "未知"
                text = f"平台：{ptmc}\n车牌：{chepai}\n地址：{地址}\n入场：{时间}\n\n"
                print(text)
                检测结果 = 发送检测(text, f"{ptmc}  {chepai}  {时间}")
                if 检测结果:
                    print(检测结果)
######     浙江云和智慧        ######
        ptmc = "1907"
        sj13 = (int(time.mktime(time.localtime(time.time())))) * 1000
        编码 = ''.join(random.choice("8HPGXRX7D0ED552QSHP8GJDJDH64679594646316497989DBJXJCNWKKSKXNDKSIDJBFN19378794QW5RRD89JGLSX5SZH4F3UZOZGDDGNRJCARKR6LKYIQOV") for _ in range(32))
        编码 = ('{"driverDealerId":0,' + f'"ts":{sj13},"authModel":1,"buyid":"","ns":"{编码}","openid":"oQI0J6QhelK62wZRW_eGzw3xH7TU"'+'}').encode('utf-8')
        编码 = base64.b64encode(编码).decode()
        url_浙江云和智慧 = f"https://public.yhzhtc.cn/api/charge/v2/api/parkOrders/msp?pageNo=1&pageSize=999&plateColor=&requestType=1&plateNo={chepai1}"
        url_浙江云和智慧2 = f"https://public.yhzhtc.cn/api/charge/v2/api/parkOrders/msp?pageNo=1&pageSize=999&plateColor=&requestType=2&plateNo={chepai1}"
        headers_浙江云和智慧 = {
            "Host":"public.yhzhtc.cn",
            "Authorization":"",
            "Sec-Fetch-Site":"same-origin",
            "Accept-Language":"zh-CN,zh-Hans;q=0.9",
            "Accept-Encoding":"gzip, deflate, br",
            "Sec-Fetch-Mode":"cors",
            "Accept":"application/json, text/plain, */*",
            "ClientType":"2",
            "User-Agent":uatou[random.randrange(0,585)].strip(),
            "Referer":"https://public.yhzhtc.cn/",
            "CustomPayload":编码,
            "Connection":"keep-alive",
            "Sec-Fetch-Dest":"empty"
        }
        try:
            #r = requests.post(url=url_浙江云和智慧, headers=headers_浙江云和智慧, json=data_浙江云和智慧)
            r = requests.get(url=url_浙江云和智慧, headers=headers_浙江云和智慧)
            r.raise_for_status()
        except:
            print(f"\n请求异常：浙江云和智慧")#{chepai}  {ptmc}\n")
        else:
            r = r.text
            #print(f"浙江云和智慧\n{r}")
            with open(rz100, "a", encoding="utf-8") as file:
                file.write(f"{ptmc}-车牌：{chepai}=={r}\n\n")
            dz = re.findall('(?<=parkName\":\").*?(?=\")',r)
            if dz != []:
                sj = re.findall('(?<=parkStartTime\":\").*?(?=\")',r)
                tl = re.findall('(?<=parkTimeText\":\").*?(?=\")',r)
                dz1 = re.findall('(?<=parkAddr\":\").*?(?=\")',r)
                地址 = dz[0] if dz != [] else "未知"
                时间 = sj[0] if sj != [] else "未知"
                停留 = tl[0] if tl != [] else "未知"
                地址1 = dz1[0] if dz1 != [] else "未知"
                text = f"平台：{ptmc}-浙江云和县\n车牌：{chepai}\n地址：{地址}\n地址：{地址1}\n入场：{时间}\n停留：{停留}\n\n"
                print(text)
                检测结果 = 发送检测(text, f"{ptmc}  {chepai}  {时间}")
                if 检测结果:
                    print(检测结果)
                
        try:
            #r = requests.post(url=url_浙江云和智慧, headers=headers_浙江云和智慧, json=data_浙江云和智慧)
            r2 = requests.get(url=url_浙江云和智慧2, headers=headers_浙江云和智慧)
            r2.raise_for_status()
        except:
            print(f"\n请求异常：浙江云和智慧")#{chepai}  {ptmc}\n")
        else:
            r = r2.text
            #print(f"浙江云和智慧\n{r}")
            with open(rz100, "a", encoding="utf-8") as file:
                file.write(f"{ptmc}-车牌：{chepai}=={r}\n\n")
            dz = re.findall('(?<=parkName\":\").*?(?=\")',r)
            if dz != []:
                sj = re.findall('(?<=parkStartTime\":\").*?(?=\")',r)
                tl = re.findall('(?<=parkTimeText\":\").*?(?=\")',r)
                全部= ''
                if len(dz) >= 2:
                    if len(dz) == len(sj) == len(tl):
                        for i in range(len(dz)):
                            全部 = f'{全部}地址：{dz[i]}\n入场：{sj[i]}\n停留：{tl[i]}\n'
                    else:
                        for i in range(len(dz) - 1):
                            全部 = f'{全部}地址：{dz[i]}\n入场：{sj[i]}\n停留：{tl[i]}\n'
                地址 = dz[0] if dz != [] else "未知"
                时间 = sj[0] if sj != [] else "未知"
                停留 = tl[0] if tl != [] else "未知"
                text = f"平台：{ptmc}-浙江云和县-路边历史\n车牌：{chepai}\n地址：{地址}\n入场：{时间}\n停留：{停留}\n\n全部记录：\n{全部}\n"
                print(text)
                检测结果 = 发送检测(text, f"{ptmc}  {chepai}  {时间}")
                if 检测结果:
                    print(检测结果)

######      浙江瑞安人民医院瑞祥停车       ######
        ptmc = "1908"
        """
        url_瑞安瑞祥停车绑定列表 = f"https://ths.huaching.com/ths/serviceWechat/myNoPaymentRecordView?parkIds=4&id=6&code=001vVL000SegMT1Djk200qVq134vVL0D&state=11"
        headers_瑞安瑞祥停车绑定列表 = {
            "Host":"ths.huaching.com",
            "Sec-Fetch-Site":"none",
            "Cookie":瑞祥验证码,
            "Connection":"keep-alive",
            "Sec-Fetch-Mode":"navigate",
            "Accept":"text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
            "User-Agent":uatou[random.randrange(0,585)].strip(),
            "Accept-Language":"zh-CN,zh-Hans;q=0.9",
            "Sec-Fetch-Dest":"document",
            "Accept-Encoding":"gzip, deflate, br"
        }
        try:
            #r = requests.post(url=url_瑞安瑞祥停车绑定列表, headers=headers_瑞安瑞祥停车绑定列表, json=data_瑞安瑞祥停车绑定列表)
            r = requests.get(url=url_瑞安瑞祥停车绑定列表, headers=headers_瑞安瑞祥停车绑定列表)
            r.raise_for_status()
        except:
            print(f"\n请求异常：瑞安瑞祥停车绑定列表")#{chepai}  {ptmc}\n")
        else:
            r = r.text
            #print(f"瑞安瑞祥停车绑定列表\n{r}")
            已绑定 = re.findall('(?<=binding-item unBind" data-car=").*?(?=\")',r)
            已绑定 = 已绑定[0] if 已绑定 != [] else "未知"
            if 已绑定 != "未知":
                #print(已绑定)
                url_瑞安人民医院瑞祥停车 = f"https://ths.huaching.com/ths/bindCarNo/deleteplateNumber"
                headers_瑞安人民医院瑞祥停车 = {
                    "Host":"ths.huaching.com",
                    "Accept":"*/*",
                    "X-Requested-With":"XMLHttpRequest",
                    "Sec-Fetch-Site":"same-origin",
                    "Accept-Language":"zh-CN,zh-Hans;q=0.9",
                    "Accept-Encoding":"gzip, deflate, br",
                    "Sec-Fetch-Mode":"cors",
                    "Content-Type":"application/x-www-form-urlencoded; charset=UTF-8",
                    "Origin":"https://ths.huaching.com",
                    
                    "User-Agent":uatou[random.randrange(0,585)].strip(),
                    "Referer":"https://ths.huaching.com/ths/serviceWechat/queryCarNo?openid=oXDUrwt2q569Pfo09KMvUd0wts4A",
                    "Connection":"keep-alive",
                    "Sec-Fetch-Dest":"empty",
                    "Cookie":瑞祥验证码
                }
                data_瑞安人民医院瑞祥停车 = {
                    "openid":"oXDUrwt2q569Pfo09KMvUd0wts4A",
                    "plateNumber":已绑定
                }
                try:
                    r = requests.post(url=url_瑞安人民医院瑞祥停车, headers=headers_瑞安人民医院瑞祥停车, data=data_瑞安人民医院瑞祥停车)
                    #r = requests.get(url=url_瑞安人民医院瑞祥停车, headers=headers_瑞安人民医院瑞祥停车)
                    r.raise_for_status()
                except:
                    print(f"\n请求异常：瑞安人民医院瑞祥停车")#{chepai}  {ptmc}\n")
                else:
                    r = r.text
                    #print(f"瑞安人民医院瑞祥停车\n{r}")
        """
        url_瑞安人民医院 = f"https://ths.huaching.com/ths/bindCarNo/addplateNumber"
        headers_瑞安人民医院 = {
            "Host":"ths.huaching.com",
            "Accept":"*/*",
            "X-Requested-With":"XMLHttpRequest",
            "Sec-Fetch-Site":"same-origin",
            "Accept-Language":"zh-CN,zh-Hans;q=0.9",
            "Accept-Encoding":"gzip, deflate, br",
            "Sec-Fetch-Mode":"cors",
            "Content-Type":"application/x-www-form-urlencoded; charset=UTF-8",
            "Origin":"https://ths.huaching.com",
            
            "User-Agent":uatou[random.randrange(0,585)].strip(),
            "Referer":"https://ths.huaching.com/ths/bindCarNo/addCarNo?openid=oXDUrwt2q569Pfo09KMvUd0wts4A&jumpType=1",
            "Connection":"keep-alive",
            "Sec-Fetch-Dest":"empty",
            "Cookie":瑞祥验证码
        }
        data_瑞安人民医院 = {
            "openid":"oXDUrwt2q569Pfo09KMvUd0wts4A",
            "plateNumber":chepai
        }
 
        try:
            r = requests.post(url=url_瑞安人民医院, headers=headers_瑞安人民医院, data=data_瑞安人民医院)
            #r = requests.get(url=url_瑞安人民医院, headers=headers_瑞安人民医院)
            r.raise_for_status()
        except:
            print(f"\n请求异常：瑞安人民医院")#{chepai}  {ptmc}\n")
        else:
            r = r.text
            messge = re.findall('(?<=messge\":\").*?(?=\")',r)
            if messge != []:
                #print(f"瑞安人民医院\n{messge}")
                with open(rz100, "a", encoding="utf-8") as file:
                    file.write(f"{ptmc}-车牌：{chepai}=={r}\n\n")
                url_瑞安人民医院瑞祥停车 = f"https://ths.huaching.com/ths/bindCarNo/deleteplateNumber"
                headers_瑞安人民医院瑞祥停车 = {
                    "Host":"ths.huaching.com",
                    "Accept":"*/*",
                    "X-Requested-With":"XMLHttpRequest",
                    "Sec-Fetch-Site":"same-origin",
                    "Accept-Language":"zh-CN,zh-Hans;q=0.9",
                    "Accept-Encoding":"gzip, deflate, br",
                    "Sec-Fetch-Mode":"cors",
                    "Content-Type":"application/x-www-form-urlencoded; charset=UTF-8",
                    "Origin":"https://ths.huaching.com",
                    
                    "User-Agent":uatou[random.randrange(0,585)].strip(),
                    "Referer":"https://ths.huaching.com/ths/serviceWechat/queryCarNo?openid=oXDUrwt2q569Pfo09KMvUd0wts4A",
                    "Connection":"keep-alive",
                    "Sec-Fetch-Dest":"empty",
                    "Cookie":瑞祥验证码
                }
                data_瑞安人民医院瑞祥停车 = {
                    "openid":"oXDUrwt2q569Pfo09KMvUd0wts4A",
                    "plateNumber":chepai
                }
 
                try:
                    r = requests.post(url=url_瑞安人民医院瑞祥停车, headers=headers_瑞安人民医院瑞祥停车, data=data_瑞安人民医院瑞祥停车)
                    #r = requests.get(url=url_瑞安人民医院瑞祥停车, headers=headers_瑞安人民医院瑞祥停车)
                    r.raise_for_status()
                except:
                    print(f"\n请求异常：瑞安人民医院瑞祥停车")#{chepai}  {ptmc}\n")
                else:
                    r = r.text
                    #print(f"瑞安人民医院瑞祥停车\n{r}")
                    #messge = re.findall('(?<=messge\":\").*?(?=\")',r)
                    #messge = messge[0] if messge != [] else r
                    #print(messge)
            else:
                #print("瑞安人民医院瑞祥停车绑定成功")
                url_瑞祥停车查询 = f"https://ths.huaching.com/ths/serviceWechat/myNoPaymentRecordView?openid=oXDUrwt2q569Pfo09KMvUd0wts4A"
                headers_瑞祥停车查询 = {
                    "Host":"ths.huaching.com",
                    "Sec-Fetch-Site":"same-origin",
                    "Accept-Encoding":"gzip, deflate, br",
                    "Cookie":瑞祥验证码,
                    "Connection":"keep-alive",
                    "Sec-Fetch-Mode":"navigate",
                    "Accept":"text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
                    "User-Agent":uatou[random.randrange(0,585)].strip(),
                    "Referer":"https://ths.huaching.com/ths/bindCarNo/addCarNo?openid=oXDUrwt2q569Pfo09KMvUd0wts4A&jumpType=1",
                    "Sec-Fetch-Dest":"document",
                    "Accept-Language":"zh-CN,zh-Hans;q=0.9"
                }
                try:
                    #r = requests.post(url=url_瑞祥停车查询, headers=headers_瑞祥停车查询, json=data_瑞祥停车查询)
                    r = requests.get(url=url_瑞祥停车查询, headers=headers_瑞祥停车查询)
                    r.raise_for_status()
                except:
                    print(f"\n请求异常：瑞祥停车查询")#{chepai}  {ptmc}\n")
                else:
                  r = r.text
                  #print(f"瑞祥停车查询\n{r}")
                  dz = re.findall('(?<=h4 class="gray-c">).*?(?=\<)',r)
                  if dz != []:
                    sj = re.findall('(?<=span style="float: right;">).*?(?=\<)',r)
                    地址 = dz[0] if dz != [] else "未知"
                    时间 = sj[0] if sj != [] else "未知"
                    
                    text = f"平台：{ptmc}\n车牌：{chepai}\n地址：{地址}\n入场：{时间}\n\n"
                    print(text)
                    检测结果 = 发送检测(text, f"{ptmc}  {chepai}  {时间}")
                    if 检测结果:
                        print(检测结果)
                url_瑞安人民医院瑞祥停车 = f"https://ths.huaching.com/ths/bindCarNo/deleteplateNumber"
                headers_瑞安人民医院瑞祥停车 = {
                    "Host":"ths.huaching.com",
                    "Accept":"*/*",
                    "X-Requested-With":"XMLHttpRequest",
                    "Sec-Fetch-Site":"same-origin",
                    "Accept-Language":"zh-CN,zh-Hans;q=0.9",
                    "Accept-Encoding":"gzip, deflate, br",
                    "Sec-Fetch-Mode":"cors",
                    "Content-Type":"application/x-www-form-urlencoded; charset=UTF-8",
                    "Origin":"https://ths.huaching.com",
                    
                    "User-Agent":uatou[random.randrange(0,585)].strip(),
                    "Referer":"https://ths.huaching.com/ths/serviceWechat/queryCarNo?openid=oXDUrwt2q569Pfo09KMvUd0wts4A",
                    "Connection":"keep-alive",
                    "Sec-Fetch-Dest":"empty",
                    "Cookie":瑞祥验证码
                }
                data_瑞安人民医院瑞祥停车 = {
                    "openid":"oXDUrwt2q569Pfo09KMvUd0wts4A",
                    "plateNumber":chepai
                }
                try:
                    r = requests.post(url=url_瑞安人民医院瑞祥停车, headers=headers_瑞安人民医院瑞祥停车, data=data_瑞安人民医院瑞祥停车)
                    #r = requests.get(url=url_瑞安人民医院瑞祥停车, headers=headers_瑞安人民医院瑞祥停车)
                    r.raise_for_status()
                except:
                    print(f"\n请求异常：瑞安人民医院瑞祥停车")#{chepai}  {ptmc}\n")
                else:
                    r = r.text
                    #print(f"瑞安人民医院瑞祥停车\n{r}")
                    #messge = re.findall('(?<=messge\":\").*?(?=\")',r)
                    #messge = messge[0] if messge != [] else r
                    #print(messge)#删除成功
    print(f"第19 浙江1-8{xhcs}遍运行结束,等待{xhjg}秒继续")
    time.sleep(xhjg)
  print(f"第19 浙江1-8结束")

def xc20():
  
  xhcs = 0   #循环次数
  xhjg = xhjg1 * 60#设置分钟数
  for i in range(xhzs):  #循环次数设置
    xhcs = xhcs + 1
    for chepai in 列表车牌:
        chepai1 = urllib.parse.quote(chepai)
        #a=random.randrange(1,3)
        #time.sleep(a)#强制等待
        with open(TZrz0, "r", encoding="utf-8") as tzrz:
            tzrz = tzrz.readlines()[-1].strip()
            if tzrz == "停止":
                sys.exit()#停止运行
            while tzrz == "暂停":
                time.sleep(60)
                with open(TZrz0, "r", encoding="utf-8") as tzrz:
                    tzrz = tzrz.readlines()[-1].strip()
        sj10 = (int(time.mktime(time.localtime(time.time()))))#时间戳
        sj13=random.randrange(100,333)#随礼3位数
        sj13 = f"{sj10}{sj13}"  #13位时间戳组合
######     哈市城泊通        ######
        ptmc = "2001"
        url_cbttc1 = f"https://zhbc.hrbcbt.com/smartparking/order?channelid=1&msgid=10000&sign=10000&msg=querylatestorder&plate={chepai1}&platecolor=blue"
        headers_cbttc1 = {
            "Host":"zhbc.hrbcbt.com",
            "Accept":"*/*",
            "Sec-Fetch-Site":"same-origin",
            "Accept-Language":"zh-CN,zh-Hans;q=0.9",
            "Accept-Encoding":"gzip, deflate, br",
            "Sec-Fetch-Mode":"cors",
            "Content-Type":"application/json; charset=utf-8",
            "Origin":"https://zhbc.hrbcbt.com",
            "User-Agent":"micromessenger",
            #"Referer":"https://zhbc.hrbcbt.com/closedSpace/index.html?code=011X2qFa1YJm3I0zK8Ia1sAEQj1X2qFz&state=eyJzZWFyY2h2YWx1ZSI6IiIsInR5cGUiOiJ3ZWl4aW4iLCJhcHB0eXBlIjoid3hwdWJsaWMiLCJnYXRlaWQiOiJ1bmRlZmluZWQifQ%3D%3D",
            
            "Connection":"keep-alive",
            "Sec-Fetch-Dest":"empty",
            #"Cookie":"acw_tc=7b39758217246792853155958ea67c6623cf065f44ba6417735c2650b1f208"
        }
        data_cbttc1 = {
            #"token":"eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJtZW1iZXJpZCI6Im9Pa0YtMUtQTnctd0NFeXdXTGpQWmpXS0VEdFUiLCJpYXQiOjE3MjQ2NzkyODYsImV4cCI6MTc1NjIxNTI4Nn0.9zI78rDpUNoAByQTHttWaPGHch81cq7nfhZ9MrsXE6w",
            "plate":chepai,
            "platecolor":"blue"
        }
        try:
            r1 = requests.post(url=url_cbttc1, headers=headers_cbttc1, json=data_cbttc1)
            #r1 = requests.get(url=url_cbttc1, headers=headers_cbttc1)
            r1.raise_for_status()
        except:
            print(f"\n请求异常：{chepai}  {ptmc} \n")
        else:
          r11 = r1.text
          #print(r11)
          dz = re.findall('(?<=parksname\":\").*?(?=\")',r11)
          if dz == []:
            with open(rz100, "a", encoding="utf-8") as file:
                file.write(f"{ptmc}-车牌：{chepai}=={r11}\n\n")
          else:
            dz = dz[0]
            sj = re.findall('(?<=parkbegin\":\").*?(?=\")',r11)
            if sj == []:
                sj = "时间未知"
            else:
                sj = sj[0]
            tl = re.findall('(?<=parkingTime\":\").*?(?=\")',r11)
            je = re.findall('(?<=realFee\":\").*?(?=\")',r11)
            if tl == []:
                tl = "时间未知"
            else:
                tl = tl[0]
            if je == []:
                je = "未知金额"
            else:
                je = je[0]
            text = f"平台：{ptmc}\n车牌：{chepai}\n地址：{dz}\n入场：{sj}\n\n"
            print(text)
            检测结果 = 发送检测(text, f"{ptmc}  {chepai}  {sj}")
            if 检测结果:
                print(检测结果)
            
    
        sj10 = (int(time.mktime(time.localtime(time.time()))))#时间戳
        sj13=random.randrange(100,333)#随礼3位数
        sj13 = f"{sj10}{sj13}"  #13位时间戳组合
######       大连尚城      ######
        ptmc = "2002"
        url_daliansctc1 = f"https://park.cloud.dlsczh.com/business/api/applets/order/createOrderAdvance"
        headers_daliansctc1 = {
            "Host":"park.cloud.dlsczh.com",
            "Connection":"keep-alive",
            
            "groupCode":"SC-Parking",
            "content-type":"application/json;charset=UTF-8",
            "Accept-Encoding":"gzip,compress,br,deflate",
            "User-Agent":"Mozilla/5.0 (iPhone; CPU iPhone OS 18_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Mobile/15E148 MicroMessenger/8.0.49(0x18003112) NetType/WIFI Language/zh_CN",
            #"Referer":"https://servicewechat.com/wx7f649c5a87e8088c/24/page-frame.html"
        }
        data_daliansctc1 = {
            "licensePlate":chepai,
            "isLogin":"true"
        }
        try:
            r1 = requests.post(url=url_daliansctc1, headers=headers_daliansctc1, json=data_daliansctc1)
            #r1 = requests.get(url=url_daliansctc1, headers=headers_daliansctc1)
            r1.raise_for_status()
        except:
            print(f"\n请求异常：{chepai}  {ptmc} \n")
        else:
          r11 = r1.text
          #print(r11)
          dz = re.findall('(?<=data\":\").*?(?=\")',r11)
          #dz = dz[0]
          dz = dz[0] if dz != "" else ""
          if dz == "":
            with open(rz100, "a", encoding="utf-8") as file:
                file.write(f"{ptmc}-车牌：{chepai}=={r11}\n\n")
          else:
            url_daliansctc2 = f"https://park.cloud.dlsczh.com/business/api/applets/order/orderDetails?orderId={dz}"
            headers_daliansctc2 = {
                "Host":"park.cloud.dlsczh.com",
                "Connection":"keep-alive",
                "groupCode":"SC-Parking",
                "content-type":"application/json;charset=UTF-8",
                "Accept-Encoding":"gzip,compress,br,deflate",
                "User-Agent":"Mozilla/5.0 (iPhone; CPU iPhone OS 18_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Mobile/15E148 MicroMessenger/8.0.49(0x18003112) NetType/WIFI Language/zh_CN",
                #"Referer":"https://servicewechat.com/wx7f649c5a87e8088c/24/page-frame.html",
            }
            try:
            #r2 = requests.post(url=url_daliansctc2, headers=headers_daliansctc2, json=data_daliansctc2)
                r2 = requests.get(url=url_daliansctc2, headers=headers_daliansctc2)
                r2.raise_for_status()
            except:
                print(f"\n请求异常：{chepai}  {ptmc}\n")
            else:
              r22 = r2.text
              dz = re.findall('(?<=parkTitle\":\").*?(?=\")',r22)
              if dz == []:
                dz = "未知"
              else:
                dz = dz[0]
              sj = re.findall('(?<=enterTime\":\").*?(?=\")',r22)
              if sj == []:
                sj = "时间未知"
              else:
                sj = sj[0]
              tl = re.findall('(?<=parkingTime\":\").*?(?=\")',r22)
              if tl == []:
                tl = "时间未知"
              else:
                tl = tl[0]
              je = re.findall('(?<=parkId\":\").*?(?=\")',r22)
              if je == []:
                je = "未知金额"
              else:
                je = je[0]
              url_daliansctc3 = f"https://park.cloud.dlsczh.com/business/api/applets/parking/parkingDetails?parkId={je}"
              headers_daliansctc3 = {
                "Host":"park.cloud.dlsczh.com",
                "Connection":"keep-alive",
                "groupCode":"SC-Parking",
                "content-type":"application/json;charset=UTF-8",
                "Accept-Encoding":"gzip,compress,br,deflate",
                "User-Agent":"Mozilla/5.0 (iPhone; CPU iPhone OS 18_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Mobile/15E148 MicroMessenger/8.0.49(0x18003112) NetType/WIFI Language/zh_CN",
                #"Referer":"https://servicewechat.com/wx7f649c5a87e8088c/24/page-frame.html",
              }
              #r3 = requests.post(url=url_daliansctc3, headers=headers_daliansctc3, json=data_daliansctc3)
              try:
                  r3 = requests.get(url=url_daliansctc3, headers=headers_daliansctc3)
                  r3.raise_for_status()
              except:
                  print(f"\n请求异常：{chepai}  {ptmc}\n")
              else:
                r33 = r3.text
                dz1 = re.findall('(?<=address\":\").*?(?=\")',r33)
                if dz1 == []:
                    dz1 = "未知"
                else:
                    dz1 = dz1[0]
                sjh = re.findall('(?<=eventPhone\":\").*?(?=\")',r33)
                sjh1 = re.findall('(?<=mchContacts\":\").*?(?=\")',r33)
                if sjh == []:
                    sjh = "未知"
                else:
                    sjh = sjh[0]
                if sjh1 == []:
                    sjh1 = "未知"
                else:
                    sjh1 = sjh1[0]
                text = f"平台：{ptmc}\n车牌：{chepai}\n地址：{dz}\n地址：{dz1}\n入场：{sj}\n停留：{tl}\n手机号：{sjh}\n手机号：{sjh1}\n\n"
                print(text)
                检测结果 = 发送检测(text, f"{ptmc}  {chepai}  {sj}")
                if 检测结果:
                    print(检测结果)
                
        """
######      沈阳美行       ######
        ptmc = "2003"
        cpsl = len(chepai)#车牌数量长度
        if cpsl == 7:
            cpys = 1#蓝牌
        if cpsl == 8:
            cpys = 3#绿牌
        url_沈阳美行1 = f"https://apollo.parkone.cn/parking_records?page_limit=3&car_ids={chepai1}-{cpys}&exit_section=inf%2C&section=&parameter_type=2&parking_ids=&city=210100"
        headers_沈阳美行1 = {
            "Host":"apollo.parkone.cn",
            "Connection":"keep-alive",
            "content-type":"application/json; charset=utf-8",
            "Authorization":lnsyyzm,
            "Accept":"application/JSON",
            "Accept-Encoding":"gzip,compress,br,deflate",
            "User-Agent":"Mozilla/5.0 (iPhone; CPU iPhone OS 18_1 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Mobile/15E148 MicroMessenger/8.0.49(0x18003121) NetType/WIFI Language/zh_CN",
            "Referer":"https://servicewechat.com/wxb3b23f913746f653/180/page-frame.html"
        }
        try:
            #r1 = requests.post(url=url_沈阳美行1, headers=headers_沈阳美行1, json=data_沈阳美行1)
            r1 = requests.get(url=url_沈阳美行1, headers=headers_沈阳美行1)
            r1.raise_for_status()
        except:
            print(f"\n请求异常：{chepai}  {ptmc}\n")
        else:
            r11 = r1.text
            r11 = r11.encode().decode('unicode_escape')
            #print(r11)
            dz = re.findall('(?<=parking_record_id": ").*?(?=\")',r11)
            #print(dz)
            if dz == []:
                with open(rz100, "a", encoding="utf-8") as file:
                    file.write(f"{ptmc}-车牌：{chepai}=={r11}\n\n")
            else:
                dz = dz[0]
                url_沈阳美行2 = f"https://apollo.parkone.cn/parking_records/{dz}/fee"
                headers_沈阳美行2 = {
                    "Host":"apollo.parkone.cn",
                    "Connection":"keep-alive",
                    "content-type":"application/json; charset=utf-8",
                    #"Authorization":"token f1c64722589c8b77a7e0b9a4487fb897",
                    "Accept":"application/JSON",
                    "Accept-Encoding":"gzip,compress,br,deflate",
                    "User-Agent":"Mozilla/5.0 (iPhone; CPU iPhone OS 18_1 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Mobile/15E148 MicroMessenger/8.0.49(0x18003121) NetType/WIFI Language/zh_CN",
                    "Referer":"https://servicewechat.com/wxb3b23f913746f653/180/page-frame.html"
                }
                try:
                    #r2 = requests.post(url=url_沈阳美行2, headers=headers_沈阳美行2, json=data_沈阳美行2)
                    r2 = requests.get(url=url_沈阳美行2, headers=headers_沈阳美行2)
                    r2.raise_for_status()
                except:
                    print(f"\n请求异常：{chepai}  {ptmc}\n")
                else:
                    r22 = r2.text
                    r22 = r22.encode().decode('unicode_escape')
                    #print(r22)
                    dz = re.findall('(?<=parking_name": ").*?(?=\")',r22)
                    if dz != []:
                        dz = dz[0]
                    sj = re.findall('(?<=start_time": ).*?(?=,)',r22)
                    if sj == []:
                        sj = "未知"
                    else:
                        sj = sj[0]
                        sj = int(sj[0:10])
                        sj1 = datetime.datetime.fromtimestamp(sj)
                    tl = re.findall('(?<=end_time": ).*?(?=,)',r22)
                    if tl == []:
                        tl = "未知"
                    else:
                        tl = tl[0]
                        # 秒数  转换?天?小时?分钟?秒
                        tl = int(tl[0:10]) - sj
                        m, s = divmod(tl, 60)#变量秒数,秒数
                        h, m = divmod(m, 60)#转换分钟数
                        d, h = divmod(h, 24)#转换天数+小时
                        tl = f"{d}天{h}时{m}分{s}秒"
                    je = re.findall('(?<=forced_merge_pay": ).*?(?=,)',r22)
                    if je == []:
                        je = "未知"
                    else:
                        je = je[0]
                    text = f"平台：{ptmc}\n车牌：{chepai}\n地址：{dz}\n入场：{sj1}\n停留：{tl}\n金额：{je}\n\n"
                    print(text)
                    检测结果 = 发送检测(text, f"{ptmc}  {chepai}  {sj}")
                    if 检测结果:
                        print(检测结果)
                    
                    
######      辽宁本溪       ######
        ptmc = "2004"
        cpsl = len(chepai)#车牌数量长度
        if cpsl == 7:
            cpys = 1#蓝牌
        if cpsl == 8:
            cpys = 3#绿牌
        url_辽宁本溪1 = f"https://apollo.parkone.cn/parking_records?page_limit=3&car_ids={chepai1}-{cpys}&exit_section=inf%2C&section=&parameter_type=2&parking_ids=&city=210500"
        headers_辽宁本溪1 = {
            "Host":"apollo.parkone.cn",
            "Connection":"keep-alive",
            "content-type":"application/json; charset=utf-8",
            "Authorization":lnsyyzm,
            "Accept":"application/JSON",
            "Accept-Encoding":"gzip,compress,br,deflate",
            "User-Agent":"Mozilla/5.0 (iPhone; CPU iPhone OS 18_1 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Mobile/15E148 MicroMessenger/8.0.49(0x18003121) NetType/WIFI Language/zh_CN",
            "Referer":"https://servicewechat.com/wxb3b23f913746f653/180/page-frame.html"
        }
        try:
            #r1 = requests.post(url=url_辽宁本溪1, headers=headers_辽宁本溪1, json=data_辽宁本溪1)
            r1 = requests.get(url=url_辽宁本溪1, headers=headers_辽宁本溪1)
            r1.raise_for_status()
        except:
            print(f"\n请求异常：{chepai}  {ptmc}\n")
        else:
            r11 = r1.text
            r11 = r11.encode().decode('unicode_escape')
            #print(r11)
            dz = re.findall('(?<=parking_record_id": ").*?(?=\")',r11)
            #print(dz)
            if dz == []:
                with open(rz100, "a", encoding="utf-8") as file:
                    file.write(f"{ptmc}-车牌：{chepai}=={r11}\n\n")
            else:
                dz = dz[0]
                url_辽宁本溪2 = f"https://apollo.parkone.cn/parking_records/{dz}/fee"
                headers_辽宁本溪2 = {
                    "Host":"apollo.parkone.cn",
                    "Connection":"keep-alive",
                    "content-type":"application/json; charset=utf-8",
                    #"Authorization":"token f1c64722589c8b77a7e0b9a4487fb897",
                    "Accept":"application/JSON",
                    "Accept-Encoding":"gzip,compress,br,deflate",
                    "User-Agent":"Mozilla/5.0 (iPhone; CPU iPhone OS 18_1 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Mobile/15E148 MicroMessenger/8.0.49(0x18003121) NetType/WIFI Language/zh_CN",
                    "Referer":"https://servicewechat.com/wxb3b23f913746f653/180/page-frame.html"
                }
                try:
                    #r2 = requests.post(url=url_辽宁本溪2, headers=headers_辽宁本溪2, json=data_辽宁本溪2)
                    r2 = requests.get(url=url_辽宁本溪2, headers=headers_辽宁本溪2)
                    r2.raise_for_status()
                except:
                    print(f"\n请求异常：{chepai}  {ptmc}\n")
                else:
                    r22 = r2.text
                    r22 = r22.encode().decode('unicode_escape')
                    #print(r22)
                    dz = re.findall('(?<=parking_name": ").*?(?=\")',r22)
                    if dz != []:
                        dz = dz[0]
                    sj = re.findall('(?<=start_time": ).*?(?=,)',r22)
                    if sj == []:
                        sj = "未知"
                    else:
                        sj = sj[0]
                        sj = int(sj[0:10])
                        sj1 = datetime.datetime.fromtimestamp(sj)
                    tl = re.findall('(?<=end_time": ).*?(?=,)',r22)
                    if tl == []:
                        tl = "未知"
                    else:
                        tl = tl[0]
                        # 秒数  转换?天?小时?分钟?秒
                        tl = int(tl[0:10]) - sj
                        m, s = divmod(tl, 60)#变量秒数,秒数
                        h, m = divmod(m, 60)#转换分钟数
                        d, h = divmod(h, 24)#转换天数+小时
                        tl = f"{d}天{h}时{m}分{s}秒"
                    je = re.findall('(?<=forced_merge_pay": ).*?(?=,)',r22)
                    if je == []:
                        je = "未知"
                    else:
                        je = je[0]
                    text = f"平台：{ptmc}\n车牌：{chepai}\n地址：{dz}\n入场：{sj1}\n停留：{tl}\n金额：{je}\n\n"
                    print(text)
                    检测结果 = 发送检测(text, f"{ptmc}  {chepai}  {sj}")
                    if 检测结果:
                        print(检测结果)
                    
        """
######      辽宁阜新       ######
        ptmc = "2005"
        url_辽宁阜新1 = f"http://wx.gateway.zenidea.com.cn/ParkingPayment/CalculateParkingFee?licensePlate={chepai1}&parkingId="
        headers_辽宁阜新1 = {
            "Host":"wx.gateway.zenidea.com.cn",
            "Cookie":"SmartSystem_WeiXinOpenId=orkMk1j2hGLm0w7GWlZh2I35svHY; SmartSystem_WeiXinUser_Request_CompnayId=1252137744270036994; SmartSystem_WeiXinUser_DefaultPlate=%e7%b2%a4B99999; ASP.NET_SessionId=23mxvg1iecwhdbum30vb2r3w",
            "Connection":"keep-alive",
            "Upgrade-Insecure-Requests":"1",
            "Accept":"text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
            "User-Agent":"Mozilla/5.0 (iPhone; CPU iPhone OS 18_1 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Mobile/15E148 MicroMessenger/8.0.49(0x18003121) NetType/WIFI Language/zh_CN",
            "Referer":"http://wx.gateway.zenidea.com.cn/ParkingPayment/LicensePlatePayment?menuEnter=True&companyId=1252137744270036994&showAdvert=True",
            "Accept-Language":"zh-CN,zh-Hans;q=0.9",
            "Accept-Encoding":"gzip, deflate"
        }
        try:
            #r1 = requests.post(url=url_辽宁阜新1, headers=headers_辽宁阜新1, json=data_辽宁阜新1)
            r1 = requests.get(url=url_辽宁阜新1, headers=headers_辽宁阜新1)
            r1.raise_for_status()
        except:
            print(f"\n请求异常：{chepai}  {ptmc}\n")
        else:
            r11 = r1.text
            #print(r11)
            dz = re.findall('(?<=PKName" value=").*?(?=\")',r11)
            if dz == []:
                with open(rz100, "a", encoding="utf-8") as file:
                    file.write(f"{ptmc}-车牌：{chepai}=={r11}\n\n")
            else:
                dz = dz[0]
                sj = re.findall('(?<=EntranceTime" value=").*?(?=\")',r11)
                if sj == []:
                    sj = "未知"
                else:
                    sj = sj[0]
                je = re.findall('(?<=Amount" value=").*?(?=\")',r11)
                if je == []:
                    je = "未知"
                else:
                    je = je[0]
                text = f"平台：{ptmc}\n车牌：{chepai}\n地址：{dz}\n入场：{sj}\n金额：{je}\n\n"
                print(text)
                检测结果 = 发送检测(text, f"{ptmc}  {chepai}  {sj}")
                if 检测结果:
                    print(检测结果)
        """
######     吉林好停车        ######
        ptmc = "2006"
        url_吉林好停车1 = f"https://public.jtjtcloudparking.com/api/charge/v2/api/parkOrders/msp/plateNo?plateNo=%E4%BA%ACA99999&plateColor=&dealerId=0&isHK=0"
        headers_吉林好停车1 = {
            "Host":"public.jtjtcloudparking.com",
            "Authorization":"",
            "Sec-Fetch-Site":"same-origin",
            "Accept-Language":"zh-CN,zh-Hans;q=0.9",
            "Accept-Encoding":"gzip, deflate, br",
            "Sec-Fetch-Mode":"cors",
            "Accept":"application/json, text/plain, */*",
            "ClientType":"2",
            "User-Agent":"Mozilla/5.0 (iPhone; CPU iPhone OS 18_1 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Mobile/15E148 MicroMessenger/8.0.49(0x18003121) NetType/WIFI Language/zh_CN",
            "Referer":"https://public.jtjtcloudparking.com/",
            "CustomPayload":"eyJucyI6Ik83UE85OUdaM0hLM0VKRDRGRktKUVFERkVSQUwwMUEzIiwidHMiOjE3MzM2MDA3NTYwMDAsImRyaXZlckRlYWxlcklkIjowLCJvcGVuaWQiOiJvazNnTjU5blhXRFE2ZkxuajQ2czV2NzVKbGlFIiwiYnV5aWQiOiIiLCJhdXRoTW9kZWwiOjF9",
            "Connection":"keep-alive",
            "Sec-Fetch-Dest":"empty"
        }
        try:
            #r1 = requests.post(url=url_吉林好停车1, headers=headers_吉林好停车1, json=data_吉林好停车1)
            r1 = requests.get(url=url_吉林好停车1, headers=headers_吉林好停车1)
            r1.raise_for_status()
        except:
            print(f"\n请求异常：{chepai}  {ptmc}\n")
        else:
            r11 = r1.text
            #print(r11)
            dz = re.findall('(?<=parkId\":).*?(?=,)',r11)
            dz1 = re.findall('(?<=uniqueId\":\").*?(?=\")',r11)
            if dz == []:
                with open(rz100, "a", encoding="utf-8") as file:
                    file.write(f"{ptmc}-车牌：{chepai}=={r11}\n\n")
            else:
              dz = dz[0]
              if dz1 != []:
                dz1 = dz1[0]
                url_吉林好停车2 = f"https://public.jtjtcloudparking.com/api/charge/v2/api/parkOrders/msp/detail"
                headers_吉林好停车2 = {
                    "Host":"public.jtjtcloudparking.com",
                    "Accept":"application/json, text/plain, */*",
                    "Authorization":"",
                    "Sec-Fetch-Site":"same-origin",
                    "Accept-Language":"zh-CN,zh-Hans;q=0.9",
                    "Accept-Encoding":"gzip, deflate, br",
                    "Sec-Fetch-Mode":"cors",
                    "Content-Type":"application/json",
                    "Origin":"https://public.jtjtcloudparking.com",
                    "ClientType":"2",
                    "User-Agent":"Mozilla/5.0 (iPhone; CPU iPhone OS 18_1 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Mobile/15E148 MicroMessenger/8.0.49(0x18003121) NetType/WIFI Language/zh_CN",
                    "Referer":"https://public.jtjtcloudparking.com/",
                    "CustomPayload":"eyJucyI6IjlDRlJHTVJHVTFEMUVNOU1DWlVENllHNkk2QjJOV1VOIiwidHMiOjE3MzM2MDA3NTcwMDAsImRyaXZlckRlYWxlcklkIjowLCJvcGVuaWQiOiJvazNnTjU5blhXRFE2ZkxuajQ2czV2NzVKbGlFIiwiYnV5aWQiOiIiLCJhdXRoTW9kZWwiOjF9",
                    
                    "Sec-Fetch-Dest":"empty",
                    "Connection":"keep-alive"
                }
                data_吉林好停车2 = {
                    "uniqueId":dz1,
                    "parkId":dz,
                    "dealerId":"0",
                    "couponCodes":[],
                    "isUseCoupon":1
                }
                try:
                    r2 = requests.post(url=url_吉林好停车2, headers=headers_吉林好停车2, json=data_吉林好停车2)
                    #r2 = requests.get(url=url_吉林好停车2, headers=headers_吉林好停车2)
                    r2.raise_for_status()
                except:
                    print(f"\n请求异常：{chepai}  {ptmc}\n")
                else:
                    r22 = r2.text
                    #print(r22)
                    dz = re.findall('(?<=parkName\":\").*?(?=\")',r22)
                    dz1 = re.findall('(?<=parkAddr\":\").*?(?=\")',r22)
                    if dz == []:
                        dz = "未知"
                    else:
                        dz = dz[0]
                    if dz1 == []:
                        dz1 = "未知"
                    else:
                        dz1 = dz1[0]
                    sj = re.findall('(?<=parkStartTime\":\").*?(?=\")',r22)
                    if sj == []:
                        sj = "未知"
                    else:
                        sj = sj[0]
                    tl = re.findall('(?<=parkTimeText\":\").*?(?=\")',r22)
                    if tl == []:
                        tl = "未知"
                    else:
                        tl = tl[0]
                    je = re.findall('(?<=feeErrorText\":\").*?(?=\")',r22)
                    if je == []:
                        je = "未知"
                    else:
                        je = je[0]
                    text = f"平台：{ptmc}\n车牌：{chepai}\n地址：{dz}\n地址：{dz1}\n入场：{sj}\n停留：{tl}\n金额：{je}\n\n"
                    print(text)
                    检测结果 = 发送检测(text, f"{ptmc}  {chepai}  {sj}")
                    if 检测结果:
                        print(检测结果)
        """   
    print(f"第20 东北1-6{xhcs}遍运行结束,等待{xhjg}秒继续")
    time.sleep(xhjg)
  print(f"第20 东北1-6结束")

def xc21():
  
  xhcs = 0   #循环次数
  xhjg = xhjg1 * 60#设置分钟数
  for i in range(xhzs):  #循环次数设置
    xhcs = xhcs + 1
    for chepai in 列表车牌:
        chepai1 = urllib.parse.quote(chepai)
        #a=random.randrange(1,3)
        #time.sleep(a)#强制等待
        with open(TZrz0, "r", encoding="utf-8") as tzrz:
            tzrz = tzrz.readlines()[-1].strip()
            if tzrz == "停止":
                sys.exit()#停止运行
            while tzrz == "暂停":
                time.sleep(60)
                with open(TZrz0, "r", encoding="utf-8") as tzrz:
                    tzrz = tzrz.readlines()[-1].strip()
        sj10 = (int(time.mktime(time.localtime(time.time()))))#时间戳
        sj13=random.randrange(100,333)#随礼3位数
        sj13 = f"{sj10}{sj13}"  #13位时间戳组合
        """
######       晋快停      ######
        ptmc = "2101"
        url_jktc1 = f"https://www.jtjt.info/jkt_app/appPayOrder/orderRecord/temporaryStopBillByPlateNo"
        headers_jktc1 = {
            "Host":"www.jtjt.info",
            "Connection":"keep-alive",
            
            "locale":"zh_CN",
            "content-type":"application/json;charset=utf-8",
            "Accept-Encoding":"gzip,compress,br,deflate",
            "User-Agent":"Mozilla/5.0 (iPhone; CPU iPhone OS 17_6_1 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Mobile/15E148 MicroMessenger/8.0.49(0x18003112) NetType/WIFI Language/zh_CN",
            #"Referer":"https://servicewechat.com/wxcdae75341787f2b9/61/page-frame.html"
        }
        data_jktc1 = {
            "plateNo":chepai,
            "resource":0,
            "enterpriseCode":"20221202164410001"
        }
        try:
            r1 = requests.post(url=url_jktc1, headers=headers_jktc1, json=data_jktc1)
            #r1 = requests.get(url=url_jktc1, headers=headers_jktc1)
            r1.raise_for_status()
        except:
            print(f"\n请求异常：{chepai}  {ptmc} \n")
        else:
          r11 = r1.text
          #print(r11)
          dz = re.findall('(?<=parkingName\":\").*?(?=\")',r11)
          if dz == []:
              with open(rz100, "a", encoding="utf-8") as file:
                  file.write(f"{ptmc}-车牌：{chepai}=={r11}\n\n")
          else:
            dz = dz[0]
            sj = re.findall('(?<=inTime\":\").*?(?=\")',r11)
            if sj == []:
                sj = "时间未知"
            else:
                sj = sj[0]
            tl = re.findall('(?<=parkingTime\":\").*?(?=\")',r11)
            je = re.findall('(?<=shouldPay\":).*?(?=\,)',r11)
            if tl == []:
                tl = "时间未知"
            else:
                tl = tl[0]
            if je == []:
                je = "未知金额"
            else:
                je = je[0]
                je = int(je) / 100
                #je = je / 100
            zp = re.findall('(?<=inUrl\":\").*?(?=\")',r11)
            if zp == []:
                print
            else:
                zp = zp[0]
            text = f"平台：{ptmc}\n车牌：{chepai}\n地址：{dz}\n入场：{sj}\n停留：{tl}\n金额：{je}元\n照片：{zp}\n\n\n"
            print(text)
            检测结果 = 发送检测(text, f"{ptmc}  {chepai}  {sj}")
            if 检测结果:
                print(检测结果)
        """
    
        sj10 = (int(time.mktime(time.localtime(time.time()))))#时间戳
        sj13=random.randrange(100,333)#随礼3位数
        sj13 = f"{sj10}{sj13}"  #13位时间戳组合
######     济南静态交通        ######
        ptmc = "2102"
        dqrq = time.strftime('%Y-%m-%d',time.localtime(time.time()))
        sj30 = sj10 - 2592000
        sj30 = datetime.datetime.fromtimestamp(sj30)
        sj30 = f"{sj30}"
        sj30 = sj30[0:10]
        url_jnjttc1 = f"http://roadms.sdzbkj.cn/arrears-bill/weChat/mainPlatform/getArrearsList?sign=8e64b8220f7f1e5979d109a86f2e40a7&appkey=1629974079425&time={sj13}"
        headers_jnjttc1 = {
            "Host":"roadms.sdzbkj.cn",
            "Accept":"application/json, text/plain, */*",
            "Accept-Language":"zh-CN,zh-Hans;q=0.9",
            "Accept-Encoding":"gzip, deflate",
            #"token":"f9e08257652deaa76de81c8225801482",
            "Content-Type":"application/json;charset=utf-8",
            "Origin":"http://roadms.sdzbkj.cn",
            "User-Agent":"Mozilla/5.0 (iPhone; CPU iPhone OS 17_6_1 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Mobile/15E148 MicroMessenger/8.0.49(0x18003112) NetType/WIFI Language/zh_CN",
            "Connection":"keep-alive",
            #"Referer":"http://roadms.sdzbkj.cn/arrears-bill/arrears-bill-temporary?cardNumber=%E9%B2%81A99999&largeCar=false",
            
            #"Cookie":"backflow=Arrears-Bill-Temporary; NineBit_Authorization=7b294da9b55ebe7844e9216d7007e24a; Wx_Authorization=83_c_mxBoZakKS2Tvi1QvTflgVgAsSA8h6HdF3QLBdiphIYDFHyXCKlCfhoG-TGUZzvyjFcWZ1Tzyiq-xnKcFZwtHuW7mKB6-QCDwZkljXbUoE; isNewRevision=1"
        }
        data_jnjttc1 = {
            "cardNumber":chepai,
            "parkId":0,
            "largeCar":"false",
            "startPage":1,
            "pageSize":10,
            "startTime":f"{sj30} 00:00:00",
            "endTime":f"{dqrq} 23:59:59"
        }
        try:
            r1 = requests.post(url=url_jnjttc1, headers=headers_jnjttc1, json=data_jnjttc1)
        #r1 = requests.get(url=url_jnjttc1, headers=headers_jnjttc1)
            r1.raise_for_status()
        except:
            print(f"\n请求异常：{chepai}  {ptmc} \n")
        else:
          r11 = r1.text
        #print(r11)
          dz = re.findall('(?<=parkDesc\":\").*?(?=\")',r11)
          if dz == []:
              with open(rz100, "a", encoding="utf-8") as file:
                  file.write(f"{ptmc}-车牌：{chepai}=={r11}\n\n")
          else:
            dz = dz[0]
            sj = re.findall('(?<=entranceDate\":\").*?(?=\")',r11)
            if sj == []:
                sj = "时间未知"
            else:
                sj = sj[0]
            zp = re.findall('(?<=url\":\").*?(?=\")',r11)
            if zp == []:
                print
            else:
                zp = zp[0]
            tl = re.findall('(?<=exitDate\":\").*?(?=\")',r11)
            je = re.findall('(?<=chargeMoney\":).*?(?=\,)',r11)
            if tl == []:
                tl = "时间未知"
            else:
                tl = tl[0]
            if je == []:
                je = "未知金额"
            else:
                je = je[0]
            text = f"平台：{ptmc}\n车牌：{chepai}\n地址：{dz}\n入场：{sj}\n离开：{tl}\n金额：{je}\n照片：{zp}\n\n"
            print(text)
            检测结果 = 发送检测(text, f"{ptmc}  {chepai}  {sj}")
            if 检测结果:
                print(检测结果)
            
    print(f"第21 山东 山西1-2{xhcs}遍运行结束,等待{xhjg}秒继续")
    time.sleep(xhjg)
  print(f"第21 山东 山西1-2结束")

def xc22():
  
  xhcs = 0   #循环次数
  xhjg = xhjg1 * 60#设置分钟数
  for i in range(xhzs):  #循环次数设置
    xhcs = xhcs + 1
    for chepai in 列表车牌:
        chepai1 = urllib.parse.quote(chepai)
        #a=random.randrange(1,3)
        #time.sleep(a)#强制等待
        with open(TZrz0, "r", encoding="utf-8") as tzrz:
            tzrz = tzrz.readlines()[-1].strip()
            if tzrz == "停止":
                sys.exit()#停止运行
            while tzrz == "暂停":
                time.sleep(60)
                with open(TZrz0, "r", encoding="utf-8") as tzrz:
                    tzrz = tzrz.readlines()[-1].strip()
        sj10 = (int(time.mktime(time.localtime(time.time()))))#时间戳
        sj13=random.randrange(100,333)#随礼3位数
        sj13 = f"{sj10}{sj13}"  #13位时间戳组合
######       西安碑林智慧      ######
        ptmc = "2201"
        url_shanxibl1 = f"https://www.xablzhtc.com/app/getParkingFeeAndNoPayList"
        headers_shanxibl1 = {
            "Host":"www.xablzhtc.com",
            "Connection":"keep-alive",
            
            "token":"3a52fc48eab242c98ab99d223e2dc35d",
            "content-type":"application/json",
            "Accept-Encoding":"gzip,compress,br,deflate",
            "User-Agent":"Mozilla/5.0 (iPhone; CPU iPhone OS 18_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Mobile/15E148 MicroMessenger/8.0.49(0x18003112) NetType/WIFI Language/zh_CN",
            "Referer":"https://servicewechat.com/wx9aeee98af3ad4ba3/57/page-frame.html"
        }
        data_shanxibl1 = {
            "carno":chepai,
            "userid":2755583,
            "openId":"o7s-Z4g77v7LBQ0XFF6_xlOE7g1o",
            "clienttype":4,
            "storeid":"",
            "paymode":"CEB_WX_MP",
            "subAppId":"wx9aeee98af3ad4ba3",
            "paytype":10,
            "mchid":"161",
            "version":"1.3.7"
        }
        try:
            r1 = requests.post(url=url_shanxibl1, headers=headers_shanxibl1, json=data_shanxibl1)
            #r1 = requests.get(url=url_shanxibl1, headers=headers_shanxibl1)
            r1.raise_for_status()
        except:
            print(f"\n请求异常：{chepai}  {ptmc} \n")
        else:
          r11 = r1.text
          #print(r11)
          dz = re.findall('(?<=parkname\":\").*?(?=\")',r11)
          if dz == []:
            with open(rz100, "a", encoding="utf-8") as file:
                file.write(f"{ptmc}-车牌：{chepai}=={r11}\n\n")
          else:
            dz = dz[0]
            sj = re.findall('(?<=intime\":\").*?(?=\")',r11)
            if sj == []:
                sj = "时间未知"
            else:
                sj = sj[0]
            tl = re.findall('(?<=parktimestr\":\").*?(?=\")',r11)
            if tl == []:
                tl = "时间未知"
            else:
                tl = tl[0]
            je = re.findall('(?<=outtime\":\").*?(?=\")',r11)
            if je == []:
                je = "未知金额"
            else:
                je = je[0]
            zp = re.findall('(?<=inpic\":\").*?(?=\")',r11)
            if zp == []:
                zp = "未知"
            else:
                zp = zp[0]
            text = f"平台：{ptmc}\n车牌：{chepai}\n地址：陕西碑林区{dz}\n入场：{sj}\n停留：{tl}\n离开：{je}\n照片：{zp}\n\n"
            print(text)
            检测结果 = 发送检测(text, f"{ptmc}  {chepai}  {sj}")
            if 检测结果:
                print(检测结果)
            
    
        sj10 = (int(time.mktime(time.localtime(time.time()))))#时间戳
        sj13=random.randrange(100,333)#随礼3位数
        sj13 = f"{sj10}{sj13}"  #13位时间戳组合
######     西安航天        ######
        ptmc = "2202"
        url_xianhtzh1 = f"https://ht.icity.irainone.com/app-api/charging"
        headers_xianhtzh1 = {
            "Host":"ht.icity.irainone.com",
            "Connection":"keep-alive",
            
            "refreshToken":"53e29fa7202249d19e0693a76e78c662",
            "content-type":"application/json;charset=UTF-8",
            #"Authorization":"Bearer 7cdc6fc0fccf434ab0b09ac34247178c",
            #"userId":"1213441",
            "Accept-Encoding":"gzip,compress,br,deflate",
            "User-Agent":"Mozilla/5.0 (iPhone; CPU iPhone OS 18_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Mobile/15E148 MicroMessenger/8.0.49(0x18003112) NetType/WIFI Language/zh_CN",
            #"Referer":"https://servicewechat.com/wx0459e0728b8d3d29/37/page-frame.html"
        }
        data_xianhtzh1 = {
            "vplNumber":chepai,
            "carType":"",
            "parkCode":"",
            "recordId":"",
            "src":"weapp",
            "sideCode":""
        }
        try:
            r1 = requests.post(url=url_xianhtzh1, headers=headers_xianhtzh1, json=data_xianhtzh1)
            #r1 = requests.get(url=url_xianhtzh1, headers=headers_xianhtzh1)
            r1.raise_for_status()
        except:
            print(f"\n请求异常：{chepai}  {ptmc} \n")
        else:
          r11 = r1.text
          dz = re.findall('(?<=parkName\":\").*?(?=\")',r11)
          if dz == []:
              with open(rz100, "a", encoding="utf-8") as file:
                  file.write(f"{ptmc}-车牌：{chepai}=={r11}\n\n")
          else:
            dz = dz[0]
            sj = re.findall('(?<=orderNoId\":).*?(?=\,)',r11)
            if sj == []:
                sj = "时间未知"
            else:
                sj = sj[0]#获取时间戳  转换日期
                sj = sj[0:10]#十位时间戳
                sj = int(sj)#转化数字
                sj = datetime.datetime.fromtimestamp(sj)#转换日期
            text = f"平台：{ptmc}\n车牌：{chepai}\n地址：当前在{dz}\n入场：{sj}\n\n"
            print(text)
            检测结果 = 发送检测(text, f"{ptmc}  {chepai}  {sj}")
            if 检测结果:
                print(检测结果)
            
        url_xianhtzh2 = f"https://ht.icity.irainone.com/app-api/payment/arrears/record"
        headers_xianhtzh2 = {
            "Host":"ht.icity.irainone.com",
            "Connection":"keep-alive",
            
            #"refreshToken":"53e29fa7202249d19e0693a76e78c662",
            "content-type":"application/json;charset=UTF-8",
            #"Authorization":"Bearer 7cdc6fc0fccf434ab0b09ac34247178c",
            #"userId":"1213441",
            "Accept-Encoding":"gzip,compress,br,deflate",
            "User-Agent":"Mozilla/5.0 (iPhone; CPU iPhone OS 18_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Mobile/15E148 MicroMessenger/8.0.49(0x18003112) NetType/WIFI Language/zh_CN",
            #"Referer":"https://servicewechat.com/wx0459e0728b8d3d29/37/page-frame.html"
        }
        data_xianhtzh2 = {
            "recordId":"",
            "vplNumber":chepai,
            "carType":"",
            "parkCode":"",
            "limit":20,
            "page":1,
            "scene":3
        }
        try:
            r2 = requests.post(url=url_xianhtzh2, headers=headers_xianhtzh2, json=data_xianhtzh2)
            #r2 = requests.get(url=url_xianhtzh2, headers=headers_xianhtzh2)
            r2.raise_for_status()
        except:
            print(f"\n请求异常：{chepai}  {ptmc}\n")
        else:
          r22 = r2.text
          dz = re.findall('(?<=parkName\":\").*?(?=\")',r22)
          if dz == []:
              with open(rz100, "a", encoding="utf-8") as file:
                  file.write(f"{ptmc}-车牌：{chepai}=={r22}\n\n")
          else:
            dz = dz[0]
            sj = re.findall('(?<=inTime\":).*?(?=\,)',r22)
            if sj == []:
                sj = "时间未知"
            else:
                sj = sj[0]#获取时间戳  转换日期
                sj = sj[0:10]#十位时间戳
                sj = int(sj)#转化数字
                sj = datetime.datetime.fromtimestamp(sj)#转换日期
            tl = re.findall('(?<=outTime\":).*?(?=\,)',r22)
            if tl == []:
                tl = "时间未知"
            else:
                tl = tl[0]#获取时间戳  转换日期
                tl = tl[0:10]#十位时间戳
                tl = int(tl)#转化数字
                tl = datetime.datetime.fromtimestamp(tl)#转换日期
            text = f"平台：{ptmc}\n车牌：{chepai}\n地址：历史在{dz}\n入场：{sj}\n离开：{tl}\n\n"
            print(text)
            检测结果 = 发送检测(text, f"{ptmc}  {chepai}  {sj}")
            if 检测结果:
                print(检测结果)
            
    
        sj10 = (int(time.mktime(time.localtime(time.time()))))#时间戳
        sj13=random.randrange(100,333)#随礼3位数
        sj13 = f"{sj10}{sj13}"  #13位时间戳组合
######        西安莲湖     ######
        ptmc = "2203"
        url_xianlhtc1 = f"https://lianhu.zimoiot.com/app/getParkingFeeAndNoPayList"
        headers_xianlhtc1 = {
            "Host":"lianhu.zimoiot.com",
            "Connection":"keep-alive",
            
            #"token":"6725391ba195416bafe7355c26ddaa2f",
            "content-type":"application/json",
            "Accept-Encoding":"gzip,compress,br,deflate",
            "User-Agent":"Mozilla/5.0 (iPhone; CPU iPhone OS 18_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Mobile/15E148 MicroMessenger/8.0.49(0x18003112) NetType/WIFI Language/zh_CN",
            #"Referer":"https://servicewechat.com/wx486ce667a7d7b907/37/page-frame.html"
        }
        data_xianlhtc1 = {
            "carno":chepai,
            "userid":1785797,
            "openId":"",
            "clienttype":4,
            "storeid":"",
            "paymode":"WX_MP",
            "subAppId":"",
            "paytype":"2",
            "mchid":"167",
            "version":"1.4.9"
        }
        try:
            r1 = requests.post(url=url_xianlhtc1, headers=headers_xianlhtc1, json=data_xianlhtc1)
            #r1 = requests.get(url=url_xianlhtc1, headers=headers_xianlhtc1)
            r1.raise_for_status()
        except:
            print(f"\n请求异常：{chepai}  {ptmc} \n")
        else:
          r11 = r1.text
          dz = re.findall('(?<=parkname\":\").*?(?=\")',r11)
          if dz == []:
              with open(rz100, "a", encoding="utf-8") as file:
                  file.write(f"{ptmc}-车牌：{chepai}=={r11}\n\n")
          else:
            dz = dz[0]
            sj = re.findall('(?<=intime\":\").*?(?=\")',r11)
            if sj == []:
                sj = "时间未知"
            else:
                sj = sj[0]
            tl = re.findall('(?<=parktimestr\":\").*?(?=\")',r11)
            if tl == []:
                tl = "时间未知"
            else:
                tl = tl[0]
            je = re.findall('(?<=outtime\":\").*?(?=\")',r11)
            if je == []:
                je = "未知金额"
            else:
                je = je[0]
            zp = re.findall('(?<=inpic\":\").*?(?=\")',r11)
            if zp == []:
                zp = "未知"
            else:
                zp = zp[0]
            text = f"平台：{ptmc}\n车牌：{chepai}\n地址：西安莲湖区{dz}\n入场：{sj}\n停留：{tl}\n离开：{je}\n照片：{zp}\n\n"
            print(text)
            检测结果 = 发送检测(text, f"{ptmc}  {chepai}  {sj}")
            if 检测结果:
                print(检测结果)
            
    
        sj10 = (int(time.mktime(time.localtime(time.time()))))#时间戳
        sj13=random.randrange(100,333)#随礼3位数
        sj13 = f"{sj10}{sj13}"  #13位时间戳组合
######       西安西高新智慧      ######
        ptmc = "2204"
        url_xianxgx1 = f"https://gaoxin.stric.cn/app/getParkingFeeAndNoPayList"
        headers_xianxgx1 = {
            "Host":"gaoxin.stric.cn",
            "Connection":"keep-alive",
            
            #"token":"ebc1922cd37f4648b0861e4d2c107aa0",
            "content-type":"application/json",
            "Accept-Encoding":"gzip,compress,br,deflate",
            "User-Agent":"Mozilla/5.0 (iPhone; CPU iPhone OS 18_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Mobile/15E148 MicroMessenger/8.0.49(0x18003112) NetType/WIFI Language/zh_CN",
            #"Referer":"https://servicewechat.com/wx686363a14b08832e/25/page-frame.html"
        }
        data_xianxgx1 = {
            "carno":chepai,
            "userid":1466498,
            "openId":"",
            "clienttype":4,
            "storeid":"",
            "paymode":"WX_MP",
            "subAppId":"",
            "paytype":"2",
            "mchid":"162",
            "version":"1.2.5"
        }
        try:
            r1 = requests.post(url=url_xianxgx1, headers=headers_xianxgx1, json=data_xianxgx1)
            #r1 = requests.get(url=url_xianxgx1, headers=headers_xianxgx1)
            r1.raise_for_status()
        except:
            with open(rz100, "a", encoding="utf-8") as file:
                  file.write(f"{ptmc}-车牌：{chepai}=={r1.text}\n\n")
        else:
          r11 = r1.text
          dz = re.findall('(?<=parkname\":\").*?(?=\")',r11)
          if dz == []:
              with open(rz100, "a", encoding="utf-8") as file:
                  file.write(f"{ptmc}-车牌：{chepai}=={r11}\n\n")
          else:
            dz = dz[0]
            sj = re.findall('(?<=intime\":\").*?(?=\")',r11)
            if sj == []:
                sj = "时间未知"
            else:
                sj = sj[0]
            tl = re.findall('(?<=parktimestr\":\").*?(?=\")',r11)
            if tl == []:
                tl = "时间未知"
            else:
                tl = tl[0]
            je = re.findall('(?<=outtime\":\").*?(?=\")',r11)
            if je == []:
                je = "未知金额"
            else:
                je = je[0]
            zp = re.findall('(?<=inpic\":\").*?(?=\")',r11)
            if zp == []:
                zp = "未知"
            else:
                zp = zp[0]
            text = f"平台：{ptmc}\n车牌：{chepai}\n地址：西安高新区{dz}\n入场：{sj}\n停留：{tl}\n离开：{je}\n照片：{zp}\n\n"
            print(text)
            检测结果 = 发送检测(text, f"{ptmc}  {chepai}  {sj}")
            if 检测结果:
                print(检测结果)
            
    
        sj10 = (int(time.mktime(time.localtime(time.time()))))#时间戳
        sj13=random.randrange(100,333)#随礼3位数
        sj13 = f"{sj10}{sj13}"  #13位时间戳组合
        """
######     西安雁塔        ######
        ptmc = "2205"
        url_xianyanta1 = f"https://xayt.icity.irainone.com/app-api/charging"
        headers_xianyanta1 = {
            "Host":"xayt.icity.irainone.com",
            "Connection":"keep-alive",
            
            #"refreshToken":"bfb3f96fceb14043a42dd2c1952bc711",
            "content-type":"application/json;charset=UTF-8",
            #"Authorization":"Bearer 0b4db17b8be44ed6a8bc856043b2578f",
            "userId":"2261291",
            "Accept-Encoding":"gzip,compress,br,deflate",
            "User-Agent":"Mozilla/5.0 (iPhone; CPU iPhone OS 18_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Mobile/15E148 MicroMessenger/8.0.49(0x18003112) NetType/WIFI Language/zh_CN",
            #"Referer":"https://servicewechat.com/wxfb70bd91c8c3b55a/57/page-frame.html"
        }
        data_xianyanta1 = {
            "vplNumber":chepai,
            "carType":"",
            "parkCode":"",
            "recordId":"",
            "src":"weapp",
            "sideCode":""
        }
        try:
            r1 = requests.post(url=url_xianyanta1, headers=headers_xianyanta1, json=data_xianyanta1)
            #r1 = requests.get(url=url_xianyanta1, headers=headers_xianyanta1)
            r1.raise_for_status()
        except:
            print(f"\n请求异常：{chepai}  {ptmc} \n")
        else:
          r11 = r1.text
          dz = re.findall('(?<=parkName\":\").*?(?=\")',r11)
          if dz == []:
              with open(rz100, "a", encoding="utf-8") as file:
                  file.write(f"{ptmc}-车牌：{chepai}=={r11}\n\n")
          else:
            dz = dz[0]
            sj = re.findall('(?<=orderNoId\":).*?(?=\,)',r11)
            if sj == []:
                sj = "时间未知"
            else:
                sj = sj[0]#获取时间戳  转换日期
                sj = sj[0:10]#十位时间戳
                sj = int(sj)#转化数字
                sj = datetime.datetime.fromtimestamp(sj)#转换日期
            text = f"平台：{ptmc}\n车牌：{chepai}\n地址：当前在{dz}\n入场：{sj}\n\n"
            print(text)
            检测结果 = 发送检测(text, f"{ptmc}  {chepai}  {sj}")
            if 检测结果:
                print(检测结果)
            
        url_xianyanta2 = f"https://xayt.icity.irainone.com/app-api/payment/arrears/record"
        headers_xianyanta2 = {
            "Host":"xayt.icity.irainone.com",
            "Connection":"keep-alive",
            
            #"refreshToken":"bfb3f96fceb14043a42dd2c1952bc711",
            "content-type":"application/json;charset=UTF-8",
            #"Authorization":"Bearer 0b4db17b8be44ed6a8bc856043b2578f",
            #"userId":"2261291",
            "Accept-Encoding":"gzip,compress,br,deflate",
            "User-Agent":"Mozilla/5.0 (iPhone; CPU iPhone OS 18_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Mobile/15E148 MicroMessenger/8.0.49(0x18003112) NetType/WIFI Language/zh_CN",
            #"Referer":"https://servicewechat.com/wxfb70bd91c8c3b55a/57/page-frame.html"
        }
        data_xianyanta2 = {
            "recordId":"",
            "vplNumber":chepai,
            "carType":"",
            "parkCode":"",
            "limit":20,
            "page":1,
            "scene":3
        }
        try:
            r2 = requests.post(url=url_xianyanta2, headers=headers_xianyanta2, json=data_xianyanta2)
            #r2 = requests.get(url=url_xianyanta2, headers=headers_xianyanta2)
            r2.raise_for_status()
        except:
            print(f"\n请求异常：{chepai}  {ptmc}\n")
        else:
          r22 = r2.text
          #print(r22)
          dz = re.findall('(?<=parkName\":\").*?(?=\")',r22)
          if dz == []:
              with open(rz100, "a", encoding="utf-8") as file:
                  file.write(f"{ptmc}-车牌：{chepai}=={r22}\n\n")
          else:
            dz = dz[0]
            sj = re.findall('(?<=inTime\":).*?(?=\,)',r22)
            if sj == []:
                sj = "时间未知"
            else:
                sj = sj[0]#获取时间戳  转换日期
                sj = sj[0:10]#十位时间戳
                sj = int(sj)#转化数字
                sj = datetime.datetime.fromtimestamp(sj)#转换日期
            tl = re.findall('(?<=outTime\":).*?(?=\,)',r22)
            if tl == []:
                tl = "时间未知"
            else:
                tl = tl[0]#获取时间戳  转换日期
                tl = tl[0:10]#十位时间戳
                tl = int(tl)#转化数字
                tl = datetime.datetime.fromtimestamp(tl)#转换日期
            text = f"平台：{ptmc}\n车牌：{chepai}\n地址：历史在{dz}\n入场：{sj}\n离开：{tl}\n\n"
            print(text)
            检测结果 = 发送检测(text, f"{ptmc}  {chepai}  {sj}")
            if 检测结果:
                print(检测结果)
        """
    print(f"第22 陕西1-5{xhcs}遍运行结束,等待{xhjg}秒继续")
    time.sleep(xhjg)
  print(f"第22 陕西1-5结束")

def xc23():
  海康频繁 = ""#海康云频繁
  xhcs = 0   #循环次数
  xhjg = xhjg1 * 60#设置分钟数
  for i in range(xhzs):  #循环次数设置
    xhcs = xhcs + 1
    for chepai in 列表车牌:
        chepai1 = urllib.parse.quote(chepai)
        #a=random.randrange(1,3)
        #time.sleep(a)#强制等待
        with open(TZrz0, "r", encoding="utf-8") as tzrz:
            tzrz = tzrz.readlines()[-1].strip()
            if tzrz == "停止":
                sys.exit()#停止运行
            while tzrz == "暂停":
                time.sleep(60)
                with open(TZrz0, "r", encoding="utf-8") as tzrz:
                    tzrz = tzrz.readlines()[-1].strip()
        sj10 = (int(time.mktime(time.localtime(time.time()))))#时间戳
        sj13=random.randrange(100,333)#随礼3位数
        sj13 = f"{sj10}{sj13}"  #13位时间戳组合
        
######     🆔一道通        ######
        ptmc = "2301"
        url_ydttc1 = f"http://www.parkicloud.com:10022/np/sys/getParkIdAndCarInfo?plate={chepai1}&_={sj13}"
        headers_ydttc1 = {
            "Host":"www.parkicloud.com:10022",
            "Content-Type":"application/x-www-form-urlencoded; charset=UTF-8",
            "Origin":"http://www.parkicloud.com",
            "Connection":"keep-alive",
            "Accept":"application/json, text/javascript, */*; q=0.01",
            "User-Agent":"Mozilla/5.0 (iPhone; CPU iPhone OS 18_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Mobile/15E148 MicroMessenger/8.0.49(0x18003112) NetType/4G Language/zh_CN",
            "Referer":"http://www.parkicloud.com/",
            "Accept-Language":"zh-CN,zh-Hans;q=0.9",
            "Accept-Encoding":"gzip, deflate"
        }
        try:
            r1 = requests.get(url=url_ydttc1, headers=headers_ydttc1)
            r1.raise_for_status()
        except:
            print(f"\n请求异常：{chepai}  {ptmc} \n")
        else:
          r11 = r1.text
          if "未找到此车辆对应的在场信息" in r11:
                with open(rz100, "a", encoding="utf-8") as file:
                    file.write(f"{ptmc}-车牌：{chepai}=={r11}\n\n")
          else:
              count = re.findall('(?<=count\":).*?(?=,)',r11)
              if count == []:
                  count = "未知"
              else:
                count = count[0]
                #print("count:",count)
                url_ydttc2 = f"http://www.parkicloud.com/bms/parkWeChat/getCarInfo?parkId={count}&plate={chepai1}&source=0&_={sj13}"
                headers_ydttc2 = {
                  "User-Agent":"Mozilla/5.0 (iPhone; CPU iPhone OS 18_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Mobile/15E148 MicroMessenger/8.0.49(0x18003112) NetType/4G Language/zh_CN",
                  "Referer":"http://www.parkicloud.com/pms/pages/wechat/weixin/generalPayEntry.html",
                }
                r2 = requests.get(url=url_ydttc2, headers=headers_ydttc2)
                r22 = r2.text
                #print("r22:",r22)
                parkName = re.findall(r'"data":"([^"]+)"', r22) or \
                             re.findall(r'"parkName":"([^"]+)"', r22)
                parkName = parkName[0] if parkName else "未知停车场"
                inTime = re.findall(r'"inTime":"([^"]+)"', r22)
                inTime = inTime[0] if inTime else "未知时长"
                stopTime = re.findall(r'"stopTime":"([^"]+)"', r22)
                stopTime = stopTime[0] if stopTime else "未知时长"
                #print("parkName",parkName)
                if parkName == "未知停车场" or parkName == "未开通电子支付":
                    url_ydttc3 = f"http://www.parkicloud.com:10022/np/sys/getTempFee?parkId={count}&plate={chepai1}&_={sj13}"
                    
                    headers_ydttc3 = {
                      "User-Agent":"Mozilla/5.0 (iPhone; CPU iPhone OS 18_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Mobile/15E148 MicroMessenger/8.0.49(0x18003112) NetType/4G Language/zh_CN",
                      "Referer":"http://www.parkicloud.com/",
                    }
                    r3 = requests.get(url=url_ydttc3, headers=headers_ydttc3)
                    r33 = r3.text
                    parkName = re.findall(r'"parkName":"([^"]+)"', r33)
                    parkName = parkName[0] if parkName else "未知停车场"
                    inTime = re.findall(r'"inTime":"([^"]+)"', r33)
                    inTime = inTime[0] if inTime else "未知时长"

                    stopTime = re.findall(r'"stopTime":"([^"]+)"', r33)
                    stopTime = stopTime[0] if stopTime else "未知时长"
                    #print("r33",r33)
                dz = parkName
                sj = inTime
                tl = stopTime
                    
                text = f"平台：{ptmc}\n车牌：{chepai}\n地址：{dz}\n入场：{sj}\n停留：{tl}\n\n"
                print(text)
                检测结果 = 发送检测(text, f"{ptmc}  {chepai}  {sj}")
                if 检测结果:
                    print(检测结果)
              
    
        sj = (int(time.mktime(time.localtime(time.time()))))
        sj13=random.randrange(100,333)
        sj = f"{sj}{sj13}"  #13位时间戳
        #print("时间戳====",sj)
#####         🆔宜泊车           #####            
        ptmc = "2302"
        url_yiboche = f"https://lpn.ebopark.com/payment/getProStop?token=&cid=1&ver=3&client=6&sign=f6902e7617ad6d782fceb083abb0d871&lat=&lng=&carno={chepai1}"  
        try:
            r = requests.get(url=url_yiboche)
            r.raise_for_status()
        except:
            print(f"\n请求异常：{chepai}  {ptmc} \n")
        else:
          r1 = r.text
          dz = re.findall(f'(?<=parkname\":\").*?(?=\")',r1)
          if dz == []:
            print
          else:
            dz = dz[0]
            sj = re.findall(f'(?<=entertime\":\").*?(?=\")',r1)
            zp = re.findall(f'(?<=carinimgid\":\").*?(?=\")',r1)
            if sj == []:
                sj = re.findall(f'(?<=trdcarintime\":\").*?(?=\")',r1)
                if sj == []:
                    sj ="时间未知"
                else:
                    sj = sj[0]
            else:
                sj = sj[0]
            if zp == []:
                zp = "未知"
            else:
                zp = zp[0]
            text = f"平台：{ptmc}\n车牌：{chepai}\n地址：{dz}\n入场：{sj}\n照片：{zp}\n\n"
            print(text)
            检测结果 = 发送检测(text, f"{ptmc}  {chepai}  {sj}")
            if 检测结果:
                print(检测结果)

        sj10 = (int(time.mktime(time.localtime(time.time()))))#时间戳
        sj13=random.randrange(100,333)#随礼3位数
        sj13 = f"{sj10}{sj13}"  #13位时间戳组合

######   🆔百胜智慧          ######
        ptmc = "2304"
        url_bszh1 = f"https://city.bisenpark.com/pay/wx/park/order/query/orderDetail/number?carNumber={chepai1}%20&carColor=0"
        headers_bszh1 = {
            "Host":"city.bisenpark.com",
            "Sec-Fetch-Site":"same-origin",
            "Accept-Language":"zh-CN,zh-Hans;q=0.9",
            "Accept-Encoding":"gzip, deflate, br",
            "Sec-Fetch-Mode":"cors",
            "Accept":"*/*",
            "User-Agent":"Mozilla/5.0 (iPhone; CPU iPhone OS 18_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Mobile/15E148 MicroMessenger/8.0.49(0x18003112) NetType/4G Language/zh_CN",
            "Connection":"keep-alive",
            "Referer":"https://city.bisenpark.com/park_wx/?code=&state=",
            "Sec-Fetch-Dest":"empty"
        }
        try:
            r1 = requests.get(url=url_bszh1, headers=headers_bszh1)
            r1.raise_for_status()
        except:
            print(f"\n请求异常：{chepai}  {ptmc} \n")
        else:
          r11 = r1.text
          dz = re.findall('(?<=sectionName\":\").*?(?=\")',r11)
          if dz == []:
            with open(rz100, "a", encoding="utf-8") as file:
                file.write(f"{ptmc}-车牌：{chepai}=={r11}\n\n")
          else:
            dz = dz[0]
            sj = re.findall('(?<=inTime\":\").*?(?=\")',r11)
            if sj == []:
                sj = "未知"
            else:
                sj = sj[0]
            tl = re.findall('(?<=carTypeName\":\").*?(?=\")',r11)
            if tl == []:
                tl = "未知"
            else:
                tl = tl[0]
            text = f"平台：{ptmc}\n车牌：{chepai}\n地址：{dz}\n入场：{sj}\n性质：{tl}\n\n"
            print(text)
            检测结果 = 发送检测(text, f"{ptmc}  {chepai}  {sj}")
            if 检测结果:
                print(检测结果)
            
        
        sj = (int(time.mktime(time.localtime(time.time()))))
        sj13=random.randrange(100,333)
        sj = f"{sj}{sj13}"  #13位时间戳
        #print("时间戳====",sj)
        """
######    🆔爱泊车         ######
        ptmc = "2305"
        cpsl = len(chepai)#车牌数量长度
        if cpsl == 7:
            url_aiboche1 = f"https://wx.aipark.com/ips/s1/tobOrder/entryPushOrderDetail"
            headers_aiboche1 = {
                "Host":"wx.aipark.com",
                "Accept":"*/*",
                "X-Requested-With":"XMLHttpRequest",
                "Accept-Language":"zh-CN,zh-Hans;q=0.9",
                "Accept-Encoding":"gzip, deflate, br",
                "Content-Type":"application/x-www-form-urlencoded; charset=UTF-8",
                "Origin":"https://wx.aipark.com",
                "User-Agent":"Mozilla/5.0 (iPhone; CPU iPhone OS 18_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Mobile/15E148 MicroMessenger/8.0.49(0x18003112) NetType/4G Language/zh_CN",
                "Connection":"keep-alive",
                "Referer":"https://wx.aipark.com/w2/static/page/parkPay-memberScan.html?0.8135457709304469",
                
                #"Cookie":"SERVERID=e458724838f145a77389c0e807583989|1728821052|1728820949; isBind=1; openid=oui7uv3eqoFB2HWp3SjVM6uNvLnY; pageUrl=https%3A%2F%2Fwx.aipark.com%2Fw2%2Fstatic%2Fpage%2FparkPay-memberScan.html%3F0.8135457709304469; token=0b33549b-e1d0-436e-9910-bb0106e2fc37; phoneNumber=16691484763; __cust=AAAAAGcLsZuIuinECF9MAg=="
            }
            data_aiboche1 = f"param=%7B%22k%22%3A%220b33549b-e1d0-436e-9910-bb0106e2fc37%22%2C%22data%22%3A%7B%22parkRecordId%22%3A%22%22%2C%22plateNumber%22%3A%22{chepai1}%22%7D%7D"
        if cpsl == 8:
            url_aiboche1 = f"https://wx.aipark.com/w2/wechat/tobOrder/inputPlateNumberQuery"
            headers_aiboche1 = {
                "Host":"wx.aipark.com",
                "Accept":"*/*",
                "X-Requested-With":"XMLHttpRequest",
                "Accept-Language":"zh-CN,zh-Hans;q=0.9",
                "Accept-Encoding":"gzip, deflate, br",
                "Content-Type":"application/x-www-form-urlencoded; charset=UTF-8",
                "Origin":"https://wx.aipark.com",
                "User-Agent":"Mozilla/5.0 (iPhone; CPU iPhone OS 18_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Mobile/15E148 MicroMessenger/8.0.49(0x18003112) NetType/4G Language/zh_CN",
                "Connection":"keep-alive",
                "Referer":"https://wx.aipark.com/w2/static/page/add_license_memberNewEnergyPay.html?0.7129449141665644",
                
                #"Cookie":"JSESSIONID=4692C79CEF2D0378E2B46E76EB10538F; SERVERID=e458724838f145a77389c0e807583989|1728821109|1728820949; isBind=1; openid=oui7uv3eqoFB2HWp3SjVM6uNvLnY; pageUrl=https%3A%2F%2Fwx.aipark.com%2Fw2%2Fstatic%2Fpage%2Fadd_license_memberNewEnergyPay.html%3F0.7129449141665644; token=0b33549b-e1d0-436e-9910-bb0106e2fc37; phoneNumber=16691484763; __cust=AAAAAGcLsZuIuinECF9MAg=="
            }
            data_aiboche1 = f"param=%7B%22data%22%3A%7B%22plateNumber%22%3A%22{chepai1}%22%7D%2C%22k%22%3A%220b33549b-e1d0-436e-9910-bb0106e2fc37%22%7D"
        try:
            r1 = requests.post(url=url_aiboche1, headers=headers_aiboche1, data=data_aiboche1)
            r1.raise_for_status()
        #r1 = requests.get(url=url_aiboche1, headers=headers_aiboche1)
        except:
            print(f"\n请求异常：{chepai}  {ptmc} \n")
        else:
          r11 = r1.text
          #print(r11)
          dz = re.findall('(?<=parkName\":\").*?(?=\")',r11)
          if dz == []:
            with open(rz100, "a", encoding="utf-8") as file:
                file.write(f"{ptmc}-车牌：{chepai}=={r11}\n\n")
          else:
            dz = dz[0]
            sj = re.findall('(?<=entryTime\":\").*?(?=\")',r11)
            if sj == []:
                sj = "未知"
            else:
                sj = sj[0]
            text = f"平台：{ptmc}\n车牌：{chepai}\n地址：{dz}\n入场：{sj}\n\n"
            print(text)
            检测结果 = 发送检测(text, f"{ptmc}  {chepai}  {sj}")
            if 检测结果:
                print(检测结果)
        """
######       爱泊车小程序      ######
        ptmc = "爱泊车小程序"
        vehicle = chepai
        plate_color = 2 if len(vehicle) == 8 else 0
        url = f'https://app-acp.aipark.com/app/2.0/order/getCarDebtList'
        headers = {
            'Host': 'app-acp.aipark.com',
            'Connection': 'keep-alive',
            #'Content-Length': '62',
            'Session-Id': '',
            'content-type': 'application/x-www-form-urlencoded',
            'source': 'applet',
            'Accept-Encoding': 'gzip,compress,br,deflate',
            'User-Agent': uatou[random.randrange(0,585)].strip(),
            'Referer': 'https://servicewechat.com/wx2b16969ea196a57e/48/page-frame.html',
        }
        data = f'plateNumber={urllib.parse.quote(vehicle)}&plateColor={plate_color}&pageNum=1&pageSize=10'
        try:
            data = requests.post(url=url, headers=headers, data=data)
            data.raise_for_status()
        except:
            print(f"\n请求异常：爱泊车小程序")#{chepai}  {ptmc}\n")
        else:
            data = data.text
            #print(f"爱泊车小程序\n{vehicle}{data}")
            if "parkAddress" not in data:
                with open(rz100, "a", encoding="utf-8") as file:
                    file.write(f"{ptmc}-车牌：{chepai}=={data}\n\n")
            else:
                inTime = re.findall(r'"entryTime"\s*:\s*"([^"]+)"', data)
                parkName = re.findall(r'"parkAddress"\s*:\s*"([^"]+)"', data)
                stopTime = re.findall(r'"parkTime"\s*:\s*"([^"]+)"', data)
                beizhu = re.findall(r'"longitude"\s*:\s*([^,]+)', data)
                beizhu1 = re.findall(r'"latitude"\s*:\s*([^}]+)', data)
                
                inTime = inTime[0] if inTime else "未知时间"
                parkName = parkName[0] if parkName else "未知车场"
                stopTime = stopTime[0] if stopTime else "未知停留"
                beizhu = f'{beizhu[0][0:3]}.{beizhu[0][3:]}' if beizhu else "未知备注"
                beizhu1 = f'{beizhu1[0][0:2]}.{beizhu1[0][2:]}' if beizhu1 else "未知备注"
                #data = re.findall(r'"\s*:\s*"([^"]+)"', data)
               
                text = f"平台：{ptmc}\n车牌：{chepai}\n地址：{parkName}\n入场：{inTime}\n停留：{stopTime}\n备注：https://uri.amap.com/marker?markers={beizhu},{beizhu1}&src=uriapi&innersrc=uriapi\n\n"
                print(text)
                检测结果 = 发送检测(text, f"{ptmc}  {chepai}  {inTime}")
                if 检测结果:
                    print(检测结果)
        
    
        sj = (int(time.mktime(time.localtime(time.time()))))
        sj13=random.randrange(100,333)
        sj = f"{sj}{sj13}"  #13位时间戳
        #print("时间戳====",sj)
        """
######       红轻停      ######
        ptmc = "红轻停"
        vehicle = chepai
        url = f'https://ecloud.hmzhtc.com/api/order/fee/queryTempFee'
        headers = {
            'Host': 'ecloud.hmzhtc.com',
            'Connection': 'keep-alive',
            #'Content-Length': '43',
            'content-type': 'application/json',
            'Access-Token': hqtyzm,
            'Accept-Encoding': 'gzip,compress,br,deflate',
            'User-Agent': uatou[random.randrange(0,585)].strip(),
            'Referer': 'https://servicewechat.com/wx22bded03a5b24c5b/64/page-frame.html',
        }
        json = {
            "carNumber":vehicle,
            "isBoxSearch":"1"
        }
        try:
            data = requests.post(url=url, headers=headers, json=json)
            data.raise_for_status()
        except:
            print(f"\n请求异常：红轻停")#{chepai}  {ptmc}\n")
        else:
            data = data.text
            #print(f"红轻停\n{vehicle}{data}")
            if "cloudParkingName" not in data:
                with open(rz100, "a", encoding="utf-8") as file:
                    file.write(f"{ptmc}-车牌：{chepai}=={data}\n\n")
            else:
                inTime = re.findall(r'"enterTime"\s*:\s*"([^"]+)"', data)
                parkName = re.findall(r'"cloudParkingName"\s*:\s*"([^"]+)"', data)
                stopTime = re.findall(r'"passportTypeName"\s*:\s*"([^"]+)"', data)
                beizhu = re.findall(r'"enterBodyPicUrl"\s*:\s*"([^"]+)"', data)
                    
                inTime = inTime[0] if inTime else "未知时间"
                parkName = parkName[0] if parkName else "未知车场"
                stopTime = stopTime[0] if stopTime else "未知停留"
                beizhu = beizhu[0] if beizhu else "未知备注"
                data = re.findall(r'"\s*:\s*"([^"]+)"', data)
               
                text = f"平台：{ptmc}\n车牌：{chepai}\n地址：{parkName}\n入场：{inTime}\n停留：{stopTime}\n备注：{beizhu}\n\n全部记录：\n{data}\n"
                print(text)
                检测结果 = 发送检测(text, f"{ptmc}  {chepai}  {inTime}")
                if 检测结果:
                    print(检测结果)
        """
              
        """
        sj = (int(time.mktime(time.localtime(time.time()))))
        sj13=random.randrange(100,333)
        sj = f"{sj}{sj13}"  #13位时间戳
        #print("时间戳====",sj)
#         🆔好多停车           #####        
        ptmc = "2307"
        url_haoduo = f"https://smart-cloud.langmy.com/carOwnerApplet/api/v1/charge/search"
        headers_haoduo = {
          'Host': 'smart-cloud.langmy.com',
          'Connection': 'keep-alive',
          'content-type': 'application/json',
          'Accept-Encoding': 'gzip,compress,br,deflate',
          'User-Agent': 'Mozilla/5.0 (iPhone; CPU iPhone OS 17_3 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Mobile/15E148 MicroMessenger/8.0.47(0x18002f2c) NetType/WIFI Language/zh_CN',
          'Referer': 'https://servicewechat.com/wxfb1e6e53534676b7/6/page-frame.html'
        }
        data_haoduo = {
          "appId" : "wxfb1e6e53534676b7",
          "thirdUserId" : "o0_WL6-pwT2SS9R_82bWWUpfrf4Y",
          "licensePlate" : chepai
        }
        try:
            r1 = requests.post(url=url_haoduo, headers=headers_haoduo, json=data_haoduo)
            r1.raise_for_status()
        except:
            print(f"\n请求异常：{chepai}  {ptmc} \n")
        else:
            r11 = r1.text
      #print(r11)
            msg = re.findall(f'(?<=msg\":\").*?(?=\")',r11)
            msg = msg[0]
            if msg == '车辆不在场内':
                with open(rz100, "a", encoding="utf-8") as file:
                    file.write(f"好多停车-车牌：{chepai}=={r11}\n\n")
            else:
              parkUuid = re.findall(f'(?<=parkUuid\":\").*?(?=\")',r11)
              businessUuid = re.findall(f'(?<=businessUuid=).*?(?=\")',r11)
              businessUuid = businessUuid[0]
              parkUuid = parkUuid[0]
              url_haoduo1 = f"https://smart-cloud.langmy.com/pkpay/getParkingOrder"
              headers_haoduo1 = {
                  'Host': 'smart-cloud.langmy.com',
                  'Accept': 'application/json, text/plain, */*',
                  'Sec-Fetch-Site': 'same-origin',
                  'Accept-Language': 'zh-CN,zh-Hans;q=0.9',
                  'Accept-Encoding': 'gzip, deflate, br',
                  'Sec-Fetch-Mode': 'cors',
                  'Content-Type': 'application/json;charset=utf-8',
                  'Origin': 'https://smart-cloud.langmy.com',
                  'User-Agent': 'Mozilla/5.0 (iPhone; CPU iPhone OS 17_3 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Mobile/15E148 MicroMessenger/8.0.47(0x18002f2c) NetType/WIFI Language/zh_CN miniProgram/wxfb1e6e53534676b7',
                  'Connection': 'keep-alive',
                  'Sec-Fetch-Dest': 'empty'
              }
              data_haoduo1 = {
                  "userId" : "o0_WL6-pwT2SS9R_82bWWUpfrf4Y",
                  "laneId" : 'null',
                  "businessUuid" : businessUuid,
                  "licensePlate" : chepai,
                  "payMethod" : "0",
                  "payClient" : "1",
                  "parkUuid" : parkUuid
              }
              try:
                  r2 = requests.post(url=url_haoduo1, headers=headers_haoduo1, json=data_haoduo1)
                  r2.raise_for_status()
              except:
                  print(f"\n请求异常：{chepai}  {ptmc}\n")
              else:
                  r21 = r2.text
        #print(r21)
                  dz = re.findall(f'(?<=parkName\":\").*?(?=\")',r21)
                  sj = re.findall(f'(?<=enterTime\":\").*?(?=\")',r21)
                  tl = re.findall(f'(?<=parkingTimeLen\":).*?(?=\,)',r21)
                  if dz == []:
                    print
                  else:
                    dz = dz[0]
                    if sj == []:
                      sj ="时间未知"
                    else:
                      sj = sj[0]
                    if tl == []:
                      print
                    else:
                      tl = tl[0]
                    text = f"平台：{ptmc}\n车牌：{chepai}\n地址：{dz}\n入场：{sj}\n停留：{tl}\n\n"
                    print(text)
                    检测结果 = 发送检测(text, f"{ptmc}  {chepai}  {sj}")
                    if 检测结果:
                        print(检测结果)
                    
        """
        sj0 = (int(time.mktime(time.localtime(time.time()))))
        #sj13=random.randrange(100,333)
        #sj = f"{sj}{sj13}"  #13位时间戳
######      🆔轻松停       ######
        ptmc = "2308"
        url_qstc1 = f"http://m.qingsongting.cn/orders/unpay/park?plateNumber={chepai1}"
        headers_qstc1 = {
            "Host":"m.qingsongting.cn",
            "Upgrade-Insecure-Requests":"1",
            "Accept":"text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
            "User-Agent":"Mozilla/5.0 (iPhone; CPU iPhone OS 17_3 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.3 Mobile/15E148 Safari/604.1",
            "Accept-Language":"zh-CN,zh-Hans;q=0.9",
            "Accept-Encoding":"gzip, deflate",
            "Connection":"keep-alive"
        }
        #r1 = requests.post(url=url_qstc1, headers=headers_qstc1, json=data_qstc1)
        try:
            r1 = requests.get(url=url_qstc1, headers=headers_qstc1)
            r1.raise_for_status()
        except:
            print(f"\n请求异常：{chepai}  {ptmc} \n")
        else:
          r11 = r1.text
          dz = re.findall('(?<=parkName\":\").*?(?=\")',r11)
          if dz == []:
            with open(rz100, "a", encoding="utf-8") as file:
                file.write(f"{ptmc}-车牌：{chepai}=={r11}\n\n")
          else:
            dz = dz[0]
            sj = re.findall('(?<=inTime\":\").*?(?=\")',r11)
            if sj == []:
                sj = "时间未知"
            else:
                sj = sj[0]
            tl = re.findall('(?<=parkTimeStr\":\").*?(?=\")',r11)
            if tl == []:
                print
            else:
                tl = tl[0]
            text = f"平台：{ptmc}\n车牌：{chepai}\n地址：{dz}\n入场：{sj}\n停留：{tl}\n"
            print(text)
            检测结果 = 发送检测(text, f"{ptmc}  {chepai}  {sj}")
            if 检测结果:
                print(检测结果)
            
            
        sj10 = (int(time.mktime(time.localtime(time.time())))) * 1000
        sj13=random.randrange(100,333)
        sj13 = f"{sj10}{sj13}"  #13位时间戳 
######       河北怀特集团  爱泊客      ######
        ptmc = "2309"
        url_futingc1 = f"http://non-standard.mops.fujica.com.cn/HuaiTe/Handle/GetParkingInfoHandle.ashx"
        headers_futingc1 = {
            "Host":"non-standard.mops.fujica.com.cn",
            "Accept":"*/*",
            "X-Requested-With":"XMLHttpRequest",
            "Accept-Language":"zh-CN,zh-Hans;q=0.9",
            "Accept-Encoding":"gzip, deflate",
            "Content-Type":"application/x-www-form-urlencoded; charset=UTF-8",
            "Origin":"http://non-standard.mops.fujica.com.cn",
            "User-Agent":"Mozilla/5.0 (iPhone; CPU iPhone OS 18_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Mobile/15E148 MicroMessenger/8.0.49(0x18003112) NetType/4G Language/zh_CN",
            "Connection":"keep-alive",
            "Referer":f"http://non-standard.mops.fujica.com.cn/HuaiTe/BizView/GetParkInfoTempCard.html?carno={chepai1}",
            
            #"Cookie":"carnos=%E5%86%80A99999%2C%E4%BA%ACA99999%2C%E4%BA%ACA99999; ASP.NET_SessionId=wege5f1taazjwsc0gi2ha0be; acw_tc=2f6a1fd717300265208926452e6053e44388e467ae007036b7665630c04803"
        }
        data_futingc1 = f"carno={chepai1}"
 
        try:
            r1 = requests.post(url=url_futingc1, headers=headers_futingc1, data=data_futingc1)
            #r1 = requests.get(url=url_futingc1, headers=headers_futingc1)
            r1.raise_for_status()
        except:
            print(f"\n请求异常：{chepai}  {ptmc}\n")
        else:
            r11 = r1.text
            #print(r11)
            dz = re.findall('(?<=ParkingName\":\").*?(?=\")',r11)
            if dz == []:
                with open(rz100, "a", encoding="utf-8") as file:
                    file.write(f"{ptmc}-车牌：{chepai}=={r11}\n\n")
            else:
                dz = dz[0]
                sj = re.findall('(?<=BeginTime\":\").*?(?=\")',r11)
                if sj == []:
                    sj = "未知"
                else:
                    sj = sj[0]
                text = f"平台：{ptmc}\n车牌：{chepai}\n地址：{dz}\n入场：{sj}\n\n"
                print(text)
                检测结果 = 发送检测(text, f"{ptmc}  {chepai}  {sj}")
                if 检测结果:
                    print(检测结果)
        
######       一通云      ######
        """
        ptmc = "一通云2310"
        url = f'http://www.yty888.com/converge/mvcapi/v1/h5/netpay/queryFee'
        headers={
            'Host': 'www.yty888.com',
            'Accept': '*/*',
            'Accept-Language': 'zh-CN,zh-Hans;q=0.9',
            'Accept-Encoding': 'gzip, deflate',
            'token': '',
            'Content-Type': 'application/json',
            'Origin': 'http://www.yty888.com',
            'User-Agent': uatou[random.randrange(0,585)].strip(),
            'Connection': 'keep-alive',
        }
        json = {
            "plateNo":chepai,
            "parkUuid":"",
            "ccbUserAgent":"",
            "urlType":"1",
            "parkName":"",
            "kuaiShouFlag":"true",
            "parkType":"1",
            "code":"",
            "empId":"",
            "deviceCode":"",
            "paySourceType":8,
            "platformCode":"",
            "traceId":"aejmlaposaolbjoa"
        }
        try:
            data = requests.post(url=url, headers=headers, json=json)
            #r1 = requests.get(url=url_hxactc1, headers=headers_hxactc1)
            data.raise_for_status()
        except:
            print(f"\n请求异常：{chepai}  {ptmc} \n")
        else:
            data = data.text
            if "pname" not in data:
                with open(rz100, "a", encoding="utf-8") as file:
                  file.write(f"{ptmc}-车牌：{chepai}=={data}\n\n")
            else:
                inTime = re.findall(r'"entryTime"\s*:\s*([^,]+)', data) or \
                        re.findall(r'"itime"\s*:\s*([^,]+)', data)
                parkName = re.findall(r'"pname"\s*:\s*"([^"]+)"', data) or \
                        re.findall(r'"location"\s*:\s*"([^"]+)"', data)
                stopTime = re.findall(r'"exitTime"\s*:\s*([^,]+)', data) or \
                        re.findall(r'"ctime"\s*:\s*([^,]+)', data)
                beizhu = re.findall(r'"url"\s*:\s*"([^"]+)"', data) or \
                        re.findall(r'"bgImg"\s*:\s*"([^"]+)"', data)
                
                inTime = inTime[0] if inTime else 0
                parkName = parkName[0] if parkName else "未知车场"
                stopTime = stopTime[0] if stopTime else 0
                beizhu = beizhu[0] if beizhu else "未知备注"
                data = re.findall(r'"\s*:\s*"([^"]+)"', data)
               
                text = f"平台：{ptmc}\n车牌：{chepai}\n地址：{parkName}\n入场：{datetime.datetime.fromtimestamp(int(inTime))}\n停留：{时分秒(int(stopTime)-int(inTime))}\n备注：{beizhu}\n整体：{data}\n\n"
                print(text)
                检测结果 = 发送检测(text, f"{ptmc}  {chepai}  {datetime.datetime.fromtimestamp(int(inTime))}")
                if 检测结果:
                    print(检测结果)
        """   

######     印象星        ######
        ptmc = "印象星2311"
        url_印象星 = f"https://inpark.scpgroup.com.cn/yinli-minapp/parking/v1/mini/getWhereCars"
        headers_印象星 = {
            "Host":"inpark.scpgroup.com.cn",
            "Connection":"keep-alive",
            #"Content-Length":"13",
            "orgCode":"G001Z005K0061",
            "content-type":"application/json; charset=UTF-8",
            "token":印象星验证码,
            "plazaCode":"G001Z005K0061",
            "phoneNumber":"15695518420",
            "mp-parking-version":"20250311A1",
            "type":"2",
            "appType":"2",
            "mp-parking-uuid":"4c4711b3-2aeb-6080-761f-508b00de00ce",
            "memberId":"1868194670020358145",
            "Accept-Encoding":"gzip,compress,br,deflate",
            "User-Agent":uatou[random.randrange(0,585)].strip(),
            "Referer":"https://servicewechat.com/wxe14f799f9d1050ed/327/page-frame.html"
        }
        data_印象星 = [chepai]
 
        try:
            data = requests.post(url=url_印象星, headers=headers_印象星, json=data_印象星)
            #r = requests.get(url=url_印象星, headers=headers_印象星)
            data.raise_for_status()
        except:
            print(f"\n请求异常：印象星")#{chepai}  {ptmc}\n")
        else:
            data = data.text
            #print(f"印象星\n{data}")
            if "piPlazaId" not in data:
                with open(rz100, "a", encoding="utf-8") as file:
                    file.write(f"{ptmc}-车牌：{chepai}=={data}\n\n")
            else:
                inTime = re.findall(r'"piPlazaId"\s*:\s*"([^"]+)"', data)
                parkName = re.findall(r'"piPlazaName"\s*:\s*"([^"]+)"', data)
                beizhu = re.findall(r'"berthCode"\s*:\s*"([^"]+)"', data)
                zhengti = re.findall(r'"\s*:\s*"([^"]+)"', data)
                inTime = inTime[0] if inTime else "未知时间"
                parkName = parkName[0] if parkName else "未知车场"
                if inTime != "未知时间":
                    url_印象星 = f"https://inpark.scpgroup.com.cn/yinli-minapp/api/v1/square/plazaInfo?plazaCode={inTime}&appType=2"
                    headers_印象星 = {
                        "Host":"inpark.scpgroup.com.cn",
                        "Connection":"keep-alive",
                        "orgCode":"G001Z006C0017",
                        "content-type":"application/json;charset=UTF-8",
                        "token":印象星验证码,
                        "plazaCode":"G001Z006C0017",
                        "phoneNumber":"15695518420",
                        "mp-parking-version":"20250311A1",
                        "type":"2",
                        "appType":"2",
                        "mp-parking-uuid":"4c4711b3-2aeb-6080-761f-508b00de00ce",
                        "memberId":"1868194670020358145",
                        "Accept-Encoding":"gzip,compress,br,deflate",
                        "User-Agent":uatou[random.randrange(0,585)].strip(),
                        "Referer":"https://servicewechat.com/wxe14f799f9d1050ed/327/page-frame.html"
                    }
                    try:
                        #r = requests.post(url=url_印象星, headers=headers_印象星, json=data_印象星)
                        data = requests.get(url=url_印象星, headers=headers_印象星)
                        data.raise_for_status()
                    except:
                        print(f"\n请求异常：印象星")#{chepai}  {ptmc}\n")
                    else:
                        data = data.text
                        #print(f"印象星\n{data}")
                        if "address" in data:
                            beizhu = re.findall(r'"address"\s*:\s*"([^"]+)"', data)
                            zhengti = re.findall(r'"\s*:\s*"([^"]+)"', data)
                        
                    url_印象星 = f"https://inpark.scpgroup.com.cn/yinli-minapp/parking/v1/park/plaza/info?plazaCode={inTime}"
                    headers_印象星 = {
                        "Host":"inpark.scpgroup.com.cn",
                        "Connection":"keep-alive",
                        "orgCode":"G001Z006C0017",
                        "content-type":"application/json;charset=UTF-8",
                        "token":印象星验证码,
                        "plazaCode":"G001Z006C0017",
                        "phoneNumber":"15695518420",
                        "mp-parking-version":"20250311A1",
                        "type":"2",
                        "appType":"2",
                        "mp-parking-uuid":"4c4711b3-2aeb-6080-761f-508b00de00ce",
                        "memberId":"1868194670020358145",
                        "Accept-Encoding":"gzip,compress,br,deflate",
                        "User-Agent":uatou[random.randrange(0,585)].strip(),
                        "Referer":"https://servicewechat.com/wxe14f799f9d1050ed/327/page-frame.html"
                    }
                    try:
                        #r = requests.post(url=url_印象星, headers=headers_印象星, json=data_印象星)
                        data = requests.get(url=url_印象星, headers=headers_印象星)
                        data.raise_for_status()
                    except:
                        print(f"\n请求异常：印象星")#{chepai}  {ptmc}\n")
                    else:
                        data = data.text
                        #print(f"印象星\n{data}")
                        if "parkId" in data:
                            inTime = re.findall(r'"parkId"\s*:\s*([^,]+)', data)
                            inTime = inTime[0] if inTime else "未知时间"
                            if parkName == "未知车场":
                                parkName = re.findall(r'"parkName"\s*:\s*"([^"]+)"', data)
                                parkName = parkName[0] if parkName else "未知车场"
                        if inTime != "未知时间":
                            url_印象星 = f"https://inpark.scpgroup.com.cn/yinli-minapp/parking/v1/parkingInfo?parkId={inTime}&memberId=1868194670020358145&carCode={chepai1}"
                            headers_印象星 = {
                                "Host":"inpark.scpgroup.com.cn",
                                "Connection":"keep-alive",
                                "orgCode":"G001Z006C0017",
                                "content-type":"application/json;charset=UTF-8",
                                "token":印象星验证码,
                                "plazaCode":"G001Z006C0017",
                                "phoneNumber":"15695518420",
                                "mp-parking-version":"20250311A1",
                                "type":"2",
                                "appType":"2",
                                "mp-parking-uuid":"4c4711b3-2aeb-6080-761f-508b00de00ce",
                                "memberId":"1868194670020358145",
                                "Accept-Encoding":"gzip,compress,br,deflate",
                                "User-Agent":uatou[random.randrange(0,585)].strip(),
                                "Referer":"https://servicewechat.com/wxe14f799f9d1050ed/327/page-frame.html"
                            }
                            try:
                                #r = requests.post(url=url_印象星, headers=headers_印象星, json=data_印象星)
                                data = requests.get(url=url_印象星, headers=headers_印象星)
                                data.raise_for_status()
                            except:
                                print(f"\n请求异常：印象星")#{chepai}  {ptmc}\n")
                            else:
                                data = data.text
                                #print(f"印象星\n{data}")
                                if "nowTime" in data:
                                    inTime = re.findall(r'"inTime"\s*:\s*([^,]+)', data)
                                    inTime = inTime[0] if inTime else 0
                stopTime = re.findall(r'"nowTime"\s*:\s*([^,]+)', data)
                stopTime = stopTime[0] if stopTime else 0
                beizhu = beizhu[0] if beizhu else "未知备注"
                text = f"平台：{ptmc}\n车牌：{chepai}\n地址：{parkName}\n入场：{datetime.datetime.fromtimestamp(int(inTime))}\n离开：{时分秒(int(stopTime)-int(inTime))}\n备注：{beizhu}\整体：{zhengti}\n\n"
                print(text)
                检测结果 = 发送检测(text, f"{ptmc}  {chepai}  {datetime.datetime.fromtimestamp(int(inTime))}")
                if 检测结果:
                    print(检测结果)
######       全球泊      ######
        ptmc = "全球泊"
        vehicle = chepai
        sj13 = str(int(time.time() * 1000))
        #编码urllib.parse.quote(vehicle)
        #plate_color = 2 if len(vehicle) == 8 else 0
        url = f'https://weixin.welinkpark.com/cws/a/pay/onParkingFee?_={sj13}'
        headers = {
            'Host': 'weixin.welinkpark.com',
            'Accept': 'application/json, text/plain, */*',
            'Sec-Fetch-Site': 'same-origin',
            'Accept-Language': 'zh-CN,zh-Hans;q=0.9',
            'Accept-Encoding': 'gzip, deflate, br',
            'Sec-Fetch-Mode': 'cors',
            'Content-Type': 'application/x-www-form-urlencoded;charset=UTF-8',
            'Origin': 'https://weixin.welinkpark.com',
            'User-Agent': uatou[random.randrange(0,585)].strip(),
            'Referer': f'https://weixin.welinkpark.com/cw/index.html?_={sj13}&&state=',
            #'Content-Length': '192',
            'Connection': 'keep-alive',
            'Sec-Fetch-Dest': 'empty',
            'Cookie': 'HiRD=ZyP9+9NGucJsKDRHS14eqO4C7asIH0tfcJeSWZak%3DbYH3; nickname=wxoe9z0v3M6m4cAV5jZ25-gLVGiEio; openid=wxoe9z0v3M6m4cAV5jZ25-gLVGiEio; qqbtoken=kyMUsaxcf8OdnmBrksk1J2p5FL/ww9DYu2eeEkXp9rHmuH69GZLT0t+4xZCDBbLR2iixGU25icWt6NL+gI4Kx+hOzDFLGUyv4Z6CxR1z4ja6ZKa4x4gvPUuks+SYU212%241745060037091; appid=wx9ccc61db1bbdb6f1; channel=qqb',
        }
        data = f'tenantId=&id={sj13}&qqbtoken=kyMUsaxcf8OdnmBrksk1J2p5FL%2Fww9DYu2eeEkXp9rHmuH69GZLT0t%2B4xZCDBbLR2iixGU25icWt6NL%2BgI4Kx%2BhOzDFLGUyv4Z6CxR1z4ja6ZKa4x4gvPUuks%2BSYU212%24{sj13}'
        try:
            data = requests.post(url=url, headers=headers, data=data)
            data.raise_for_status()
        except:
            print(f"\n请求异常：全球泊")#{chepai}  {ptmc}\n")
        else:
            data = data.text
            #print(f"全球泊\n{vehicle}{data}")
            if "tenantName" not in data:
                with open(rz100, "a", encoding="utf-8") as file:
                    file.write(f"{ptmc}-车牌：{chepai}=={data}\n\n")
            else:
                inTime = re.findall(r'"enterTime"\s*:\s*"([^"]+)"', data)
                parkName = re.findall(r'"tenantName"\s*:\s*"([^"]+)"', data)
                stopTime = re.findall(r'"province"\s*:\s*"([^"]+)"', data)
                beizhu1 = re.findall(r'"city"\s*:\s*"([^"]+)"', data)
                beizhu = re.findall(r'"telephone"\s*:\s*"([^"]+)"', data)
                beizhu2 = re.findall(r'"areaname"\s*:\s*"([^"]+)"', data)
                
                inTime = inTime[0] if inTime else "未知时间"
                parkName = parkName[0] if parkName else "未知车场"
                stopTime = stopTime[0] if stopTime else "未知省份"
                beizhu = beizhu[0] if beizhu else "未知手机号"
                beizhu1 = beizhu1[0] if beizhu1 else "未知城市"
                beizhu2 = beizhu2[0] if beizhu2 else "未知车场"
                
                text = f"平台：{ptmc}\n车牌：{chepai}\n地址：{parkName}-{beizhu2}\n入场：{inTime}\n停留：{stopTime}-{beizhu1}\n备注：车场电话：{beizhu}\n\n"
                print(text)
                检测结果 = 发送检测(text, f"{ptmc}  {chepai}  {inTime}")
                if 检测结果:
                    print(检测结果)
        
        

    print(f"第23 综合1-12{xhcs}遍运行结束,等待{xhjg}秒继续")
    time.sleep(xhjg)
  print(f"第23 综合1-12结束")
def xc24():
  zwtcfs = 0#知位停车 
  etchs = 0  #ETCP   ID起步点数
  
  xhcs = 0   #循环次数
  xhjg = xhjg1 * 60#设置分钟数
  for i in range(xhzs):  #循环次数设置
    xhcs = xhcs + 1
    for chepai in 列表车牌:
        chepai1 = urllib.parse.quote(chepai)
        #a=random.randrange(1,3)
        #time.sleep(a)#强制等待
        with open(TZrz0, "r", encoding="utf-8") as tzrz:
            tzrz = tzrz.readlines()[-1].strip()
            if tzrz == "停止":
                sys.exit()#停止运行
            while tzrz == "暂停":
                time.sleep(60)
                with open(TZrz0, "r", encoding="utf-8") as tzrz:
                    tzrz = tzrz.readlines()[-1].strip()
        a=random.randrange(1,3)
        #print(f"等待{a}秒")
        time.sleep(a) #等待随机1-3秒一个
        sj = (int(time.mktime(time.localtime(time.time()))))
        sj13=random.randrange(100,333)
        sj = f"{sj}{sj13}"  #13位时间戳
        #print("时间戳====",sj)
######      知位停车       ######
        ptmc = "2401"
        url_zhiwei = f"https://web.icecloud-car.com/mp/park/park?plateNum={chepai1}"
        headers_zhiwei = {
          "Host":"web.icecloud-car.com",
          "Accept":"application/json, text/javascript, */*; q=0.01",
          "X-Requested-With":"XMLHttpRequest",
          "Sec-Fetch-Site":"same-origin",
          "Accept-Language":"zh-CN,zh-Hans;q=0.9",
          "Accept-Encoding":"gzip, deflate",
          "Sec-Fetch-Mode":"cors",
          "accessToken":zwtcyzm,
          "Content-Type":"application/json",
          "User-Agent":"Mozilla/5.0 (iPhone; CPU iPhone OS 17_3 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Mobile/15E148 MicroMessenger/8.0.47(0x18002f2c) NetType/4G Language/zh_CN",
          "Referer":"https://web.icecloud-car.com/mpview/page/query.html",
          "Connection":"keep-alive",
          "Sec-Fetch-Dest":"empty"
        }
        try:
            r1 = requests.get(url=url_zhiwei, headers=headers_zhiwei)
            #print(r1.text)
            r1.raise_for_status()
        except:
            print(f"\n请求异常：{chepai}  {ptmc} \n")
        else:
          r12 = r1.text
          #print(r12)
          msg = re.findall('(?<=msg\":\").*?(?=\")',r12)
          if msg == []:
              print
          else:
            msg = msg[0]
            if msg == "认证失败":
              if zwtcfs == 0:
                text = "知位需要更新"
                问题结果 = 发送问题(text)
                if 问题结果:
                    print(问题结果)
                zwtcfs = 1
              else:
                print("知位停车请尽快更新")
            else:
              if msg == "请稍后重试":
                print
              else:
                zwtcfs = 0
          sj = (re.findall(r"(?<=enterTime\":).*?(?=\,)", r12))
          if sj == []:
              sj ="时间未知"
          else:
              sj = sj[0]
              sj = sj[0:10]
              sj = int(sj)#转换数字
              #时间戳转换日期yyyy-dd-ss
              sj = datetime.datetime.fromtimestamp(sj)
          tl = (re.findall(r"(?<=parkTime\":\").*?(?=\")", r12))
          if tl == []:
              print
          else:
              tl = tl[0]
          dz = (re.findall(r"(?<=parkName\":\").*?(?=\")", r12))
          if dz == []:
              with open(rz100, "a", encoding="utf-8") as file:
                  file.write(f"知位停车临时-车牌：{chepai}=={r12}\n\n")
          else:
            dz = dz[0]
            text = f"平台：{ptmc}临时\n车牌：{chepai}\n地址：{dz}\n入场：{sj}\n停留：{tl}\n\n"
            print(text)
            检测结果 = 发送检测(text, f"{ptmc}  {chepai}  {sj}")
            if 检测结果:
                print(检测结果)
            
        time.sleep(1)
        url_zwtc2 = f"https://web.icecloud-car.com/mp/month/info?pageNo=1&searchKey={chepai1}&pageSize=10"
        headers_zwtc2 = {
            "Host":"web.icecloud-car.com",
            "Accept":"application/json, text/javascript, */*; q=0.01",
            "X-Requested-With":"XMLHttpRequest",
            "Sec-Fetch-Site":"same-origin",
            "Accept-Language":"zh-CN,zh-Hans;q=0.9",
            "Accept-Encoding":"gzip, deflate, br",
            "Sec-Fetch-Mode":"cors",
            "accessToken":zwtcyzm,
            "Content-Type":"application/json",
            "User-Agent":"Mozilla/5.0 (iPhone; CPU iPhone OS 17_6_1 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Mobile/15E148 MicroMessenger/8.0.49(0x18003112) NetType/WIFI Language/zh_CN",
            "Connection":"keep-alive",
            "Sec-Fetch-Dest":"empty"
        }
        #r2 = requests.post(url=url_zwtc2, headers=headers_zwtc2, json=data_zwtc2)
        try:
            r2 = requests.get(url=url_zwtc2, headers=headers_zwtc2)
            r2.raise_for_status()
        except:
            print(f"\n请求异常：{chepai}  {ptmc}\n")
        else:
          r22 = r2.text
          sj = (re.findall(r"(?<=endTime\":).*?(?=\,)", r22))
          if sj == []:
              sj ="时间未知"
          else:
              sj = sj[0]
              sj = sj[0:10]
              sj = int(sj)#转换数字
              #时间戳转换日期yyyy-dd-ss
              sj = datetime.datetime.fromtimestamp(sj)
          sj1 = (re.findall(r"(?<=startTime\":).*?(?=\,)", r22))
          if sj1 == []:
              sj1 ="时间未知"
          else:
              sj1 = sj1[0]
              sj1 = sj1[0:10]
              sj1 = int(sj1)#转换数字
              #时间戳转换日期yyyy-dd-ss
              sj1 = datetime.datetime.fromtimestamp(sj1)
          dz1 = re.findall('(?<=productName\":\").*?(?=\")',r22)
          if dz1 == []:
              print
          else:
              dz1 = dz1[0]
          sjh = re.findall('(?<=phone\":\").*?(?=\")',r22)
          if sjh == []:
              print
          else:
              sjh = sjh[0]
          tl = (re.findall(r"(?<=cardOwner\":\").*?(?=\")", r22))
          if tl == []:
              print
          else:
              tl = tl[0]
          dz = (re.findall(r"(?<=parkName\":\").*?(?=\")", r22))
          if dz == []:
              with open(rz100, "a", encoding="utf-8") as file:
                  file.write(f"知位停车月租-车牌：{chepai}=={r22}\n\n")
          else:
            dz = dz[0]
            text = f"平台：{ptmc}月租\n车牌：{chepai}\n地址：{dz}--{dz1}\n入场：{sj1}--{sj}\n车主：{tl}\n手机：{sjh}\n\n"
            print(text)
            检测结果 = 发送检测(text, f"{ptmc}  {chepai}  {sj}")
            if 检测结果:
                print(检测结果)
            
        """
        sj10 = (int(time.mktime(time.localtime(time.time()))))
        
######     🆔停ETCP        ######
        ptmc = "2402"
        sj13=random.randrange(100,333)
        sj18=random.randrange(10000000,99966633)
        sj13 = f"{sj10}{sj13}"  #13位时间戳
        sj18 = f"{sj10}{sj18}"  #18位时间戳   
        """
        """
        with open("etcpyzm.txt", "r") as f:
            lines = f.readlines()
            reqId = lines[-1]
            reqId1 = reqId.strip()
            #print(reqId1)
        """
        """
        #etchs = 0  #ETCP   ID起步点数
        
        url_etcp = f"https://api-c-prod.etcp.cn/parking-core/payment/v1/pass"
        headers_etcp = {
            "Host":"api-c-prod.etcp.cn",
            "Connection":"keep-alive",
            
            "versionName":"5.5.0",
            "content-type":"application/x-www-form-urlencoded",
            "ayaya-v":"2.9.54",
            "ayaya-u":sj18,
            "version":"2.9.54",
            "bizTime":sj13,
            "Accept-Encoding":"gzip,compress,br,deflate",
            "User-Agent":"Mozilla/5.0 (iPhone; CPU iPhone OS 17_3 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Mobile/15E148 MicroMessenger/8.0.49(0x18003137) NetType/WIFI Language/zh_CN"
        }
        data_etcp = f"plateNumber={chepai1}"
        try:
            r1 = requests.post(url=url_etcp, headers=headers_etcp, data=data_etcp)
            r1.raise_for_status()
        except:
            print(f"\n请求异常：{chepai}  {ptmc} \n")
        else:
          r11 = r1.text
          #print(f"etcp\n{r11}")
          msg = re.findall('(?<=message\":\").*?(?=\")',r11)
          if msg == []:
              with open(rz100, "a") as file:
                  file.write(f"{ptmc}\n车牌号：{chepai}{r11}\n\n")
          else:
            msg = msg[0]
            if msg == "business failed":
                with open(rz100, "a") as file:
                    file.write(f"{ptmc}\n车牌号：{chepai}{r11}\n\n")
            else:
              if msg == "no order":
                  xz = f"临时车"
              else:
                  xz = f"月租车"
              reqId = [
                  "orbwc0e3IWLDgZYVP7pfx3p0iolY",
                  "orbwc0YjDXS9LuHN5-FFUKZJ-wx4"
              ]
              if etchs == 2:
                  etchs = 0
              reqId1 = reqId[etchs]
              etchs = etchs + 1
              url_etcp2 = f"https://api-c-prod.etcp.cn/parking-core/parking/v1/record?plateNumber={chepai1}&openId={reqId1}"
              headers_etcp2 = {
                  "Host":"api-c-prod.etcp.cn",
                  "Connection":"keep-alive",
                  "versionName":"5.5.0",
                  "content-type":"application/json",
                  "openId":reqId1,
                  "ayaya-v":"2.9.64",
                  "ayaya-u":sj18,
                  "version":"2.9.64",
                  "bizTime":sj13,
                  "Accept-Encoding":"gzip,compress,br,deflate",
                  "User-Agent":"Mozilla/5.0 (iPhone; CPU iPhone OS 17_6_1 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Mobile/15E148 MicroMessenger/8.0.29(0x18001d38) NetType/WIFI Language/zh_CN",
                  "Referer":"https://servicewechat.com/wxc07f9d67923d676d/465/page-frame.html",
              }
              try:
                  r2 = requests.get(url=url_etcp2, headers=headers_etcp2)
                  r2.raise_for_status()
              except:
                  print(f"\n请求异常：{chepai}  {ptmc}\n")
              else:
                r22 = r2.text
                #print(r22)
                SynId = re.findall('(?<=recordSynId\":\").*?(?=\")',r22)
                sj = re.findall('(?<=entranceTime\":\").*?(?=\")',r22)
                if sj == []:
                  sj = "时间未知"
                else:
                  sj = sj[0]
                dz = "查询错误❌,请检查"
                tl = "时间未知"
                r33 = "未知错误❌"
                if SynId == []:
                  print
                else:
                  SynId = SynId[0]
                  url_etcp3 = f"https://api-c-prod.etcp.cn/parking-core/fee/v1/parking/online?paySource=34&payWay=2&payFrom=58&openId={reqId1}&plateColore=&recordSynId={SynId}"
                  headers_etcp3 = {
                    "Host":"api-c-prod.etcp.cn",
                    "Connection":"keep-alive",
                    "versionName":"5.5.0",
                    "content-type":"application/json",
                    "openId":reqId1,
                    "ayaya-v":"2.9.64",
                    "ayaya-u":sj18,
                    "version":"2.9.64",
                    "bizTime":sj13,
                    "Accept-Encoding":"gzip,compress,br,deflate",
                    "User-Agent":"Mozilla/5.0 (iPhone; CPU iPhone OS 17_6_1 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Mobile/15E148 MicroMessenger/8.0.29(0x18001d38) NetType/WIFI Language/zh_CN",
                    "Referer":"https://servicewechat.com/wxc07f9d67923d676d/465/page-frame.html",
                  }
                  #r3 = requests.post(url=url_etcp3, headers=headers_etcp3, json=data_etcp3)
                  try:
                      r3 = requests.get(url=url_etcp3, headers=headers_etcp3)
                      r3.raise_for_status()
                  except:
                      print(f"\n请求异常：{chepai}  {ptmc}\n")
                  else:
                    r33 = r3.text
                    #print(r33)
                    dz = re.findall('(?<=aliasName\":\").*?(?=\")',r33)
                    tl = re.findall('(?<=stayTime\":\").*?(?=\")',r33)
                    if dz == []:
                      dz = re.findall('(?<=parkingName\":\").*?(?=\")',r33)
                      dz = dz[0]
                    else:
                      dz = dz[0]
                    if tl == []:
                      print
                    else:
                      tl = tl[0]
                    text = f"平台：{ptmc}\n车牌：{chepai}\n地址：{dz}\n入场：{sj}\n性质：{xz}\n停留：{tl}\n\n"
                    print(text)
                    检测结果 = 发送检测(text, f"{ptmc}  {chepai}  {sj}")
                    if 检测结果:
                        print(检测结果)
        """
######       海康云      ######
        ptmc = "海康云"
        vehicle = chepai
        url = f'https://public.hikparking.com/api/charge/v2/api/parkOrders/msp?pageNo=1&pageSize=999&requestType=1&plateNo={urllib.parse.quote(vehicle)}&dealerId=0'
        headers = {
            'Host': 'public.hikparking.com',
            'Authorization': '',
            'Sec-Fetch-Site': 'same-origin',
            'Accept-Language': 'zh-CN,zh-Hans;q=0.9',
            'Accept-Encoding': 'gzip, deflate, br',
            'Sec-Fetch-Mode': 'cors',
            'Accept': 'application/json, text/plain, */*',
            'ClientType': '2',
            'User-Agent': uatou[random.randrange(0,585)].strip(),
            'Referer': 'https://public.hikparking.com/',
            'CustomPayload': 'oAqV1Qgjz3KRiOfhRavnvMCnT81twLIskokDtPIxyZx/Q3s3M1Eux6GBjpvdX4vfcZgVNabXCP5u8rhYEDEH/z7WyzLLC+c+GqoHnoIZ/zw22H1u/fDt/+kuno2tn5SZEzxHjFpD1dVcGLn0YnenjuHdukxooSU6vHRAFs2GBAAlC16QiCRZyYvqjEbv9H2jLgC4eU1lE848EbDKNPMLxY8Vc7DhRXlVOLgxBGgQIXQIz2/z145msDnGY3chr0mrUFChvN1tfnCfSVuiaJgOkg==',
            'Connection': 'keep-alive',
            'Sec-Fetch-Dest': 'empty',
        }
        
        try:
            data = requests.get(url=url, headers=headers)
            data.raise_for_status()
        except:
            print(f"\n请求异常：海康云")#{chepai}  {ptmc}\n")
        else:
            data = data.text
            #print(f"海康云\n{vehicle}{data}")
            if "uniqueId" not in data:
                with open(rz100, "a", encoding="utf-8") as file:
                    file.write(f"{ptmc}-车牌：{chepai}=={data}\n\n")
            else:
                uniqueId = re.findall(r'"uniqueId"\s*:\s*"([^"]+)"', data)
                parkId = re.findall(r'"parkId"\s*:\s*([^,]+)', data)
                uniqueId = uniqueId[0] if uniqueId else "未知uniqueId"
                parkId = parkId[0] if parkId else "未知parkId"
                inTime = re.findall(r'"parkStartTime"\s*:\s*"([^"]+)"', data)
                parkName = re.findall(r'"parkName"\s*:\s*"([^"]+)"', data)
                stopTime = re.findall(r'"parkTimeText"\s*:\s*"([^"]+)"', data)
                
                inTime = inTime[0] if inTime else "未知时间"
                parkName = parkName[0] if parkName else "未知车场"
                stopTime = stopTime[0] if stopTime else "未知省份"
                
                if '未知' not in f'{uniqueId}{parkId}':
                    url = f'https://public.hikparking.com/api/charge/v2/api/parkOrderAppeals/msp?parkId={parkId}&uniqueId={uniqueId}'
                    headers = {
                        'Host': 'public.hikparking.com',
                        #'Authorization': 'eyJhbGciOiJIUzUxMiJ9.eyJzdWIiOiJBdXRob3JpemF0aW9uIiwicGF5bG9hZCI6IntcImV4cGlyZWRcIjo0MzE5MCxcInByb2R1Y3RDb2RlXCI6XCIxNjAyNDgyMjM3NzkwMDM3XCIsXCJ0aW1lXCI6XCIxNzQ4Mjc0ODk2NDM5XCIsXCJ0eXBlXCI6MCxcInVzZXJJZFwiOjU5OTI3NTc2MDM3NzMyMCxcInVzZXJOYW1lXCI6XCJISUs0NDIyMTk3MlwifSJ9.ejXj_T3_hIQJ6SHwyWEfxlpcoZY18_dyaHNMKKhZSTC6OXVgqcH0aQD1BLD6BJX0rus7KrZkAx6jWeh80NoU8Q',
                        'Sec-Fetch-Site': 'same-origin',
                        'Accept-Language': 'zh-CN,zh-Hans;q=0.9',
                        'Accept-Encoding': 'gzip, deflate, br',
                        'Sec-Fetch-Mode': 'cors',
                        'Accept': 'application/json, text/plain, */*',
                        'ClientType': '2',
                        'User-Agent': uatou[random.randrange(0,585)].strip(),
                        'Referer': 'https://public.hikparking.com/',
                        'CustomPayload': 'bFJ12LpegVoUGoI42zaJspz21oI1jaDSEcd3/1uI7mRIiZUXAYzmt8BWL+PhoBkizHhOA8l6+HMOClpIF37yWggc3lfNbZUcmbjTPgJ8+1A22H1u/fDt/+kuno2tn5SZEzxHjFpD1dVcGLn0YnenjuHdukxooSU6vHRAFs2GBAAlC16QiCRZyYvqjEbv9H2jLgC4eU1lE848EbDKNPMLxY8Vc7DhRXlVOLgxBGgQIXQIz2/z145msDnGY3chr0mrUFChvN1tfnCfSVuiaJgOkg==',
                        'Connection': 'keep-alive',
                        'Sec-Fetch-Dest': 'empty',
                        #'Cookie': 'refreshToken=eyJhbGciOiJIUzUxMiJ9.eyJzdWIiOiJSZWZyZXNoVG9rZW4iLCJwYXlsb2FkIjoie1wicHJvZHVjdENvZGVcIjpcIjE2MDI0ODIyMzc3OTAwMzdcIixcImV4cGlyZWRcIjo0MzIwMCxcInRpbWVcIjpcIjE3NDgyNzQ4OTY0NDFcIixcInR5cGVcIjowLFwidXNlck5hbWVcIjpcIkhJSzQ0MjIxOTcyXCJ9In0.lj4l2lMYWwjmnYIdXSrHDpiQEOkg_q--GR-7KSXdxEIJN4IN76tAaENj68HI3W4d7YT6kRfYQODnQ_ze8sJeFA; token=eyJhbGciOiJIUzUxMiJ9.eyJzdWIiOiJBdXRob3JpemF0aW9uIiwicGF5bG9hZCI6IntcImV4cGlyZWRcIjo0MzE5MCxcInByb2R1Y3RDb2RlXCI6XCIxNjAyNDgyMjM3NzkwMDM3XCIsXCJ0aW1lXCI6XCIxNzQ4Mjc0ODk2NDM5XCIsXCJ0eXBlXCI6MCxcInVzZXJJZFwiOjU5OTI3NTc2MDM3NzMyMCxcInVzZXJOYW1lXCI6XCJISUs0NDIyMTk3MlwifSJ9.ejXj_T3_hIQJ6SHwyWEfxlpcoZY18_dyaHNMKKhZSTC6OXVgqcH0aQD1BLD6BJX0rus7KrZkAx6jWeh80NoU8Q',
                    }
                    
                    try:
                        data = requests.get(url=url, headers=headers)
                        data.raise_for_status()
                    except:
                        print(f"\n请求异常：海康云")#{chepai}  {ptmc}\n")
                    else:
                        data = data.text
                        parkName = re.findall(r'"parkName"\s*:\s*"([^"]+)"', data)
                        parkName = parkName[0] if parkName else "未知车场"
                text = f"平台：{ptmc}\n车牌：{chepai}\n地址：{parkName}\n入场：{inTime}\n停留：{stopTime}\nuniqueId：{uniqueId}\nparkId：{parkId}\n"
                print(text)
                检测结果 = 发送检测(text, f"{ptmc}  {chepai}  {inTime}")
                if 检测结果:
                    print(检测结果)
    print(f"第24 综合延时1-3  ETCP{xhcs}遍运行结束,等待{xhjg}秒继续")
    time.sleep(xhjg)
  print(f"第24 综合延时1-3 ETCP结束")

def xc25():
  
  xhcs = 0   #循环次数
  xhjg = xhjg1 * 60#设置分钟数
  for i in range(xhzs):  #循环次数设置
    xhcs = xhcs + 1
    for chepai in 列表车牌:
        chepai1 = urllib.parse.quote(chepai)
        #a=random.randrange(1,3)
        #time.sleep(a)#强制等待
        with open(TZrz0, "r", encoding="utf-8") as tzrz:
            tzrz = tzrz.readlines()[-1].strip()
            if tzrz == "停止":
                sys.exit()#停止运行
            while tzrz == "暂停":
                time.sleep(60)
                with open(TZrz0, "r", encoding="utf-8") as tzrz:
                    tzrz = tzrz.readlines()[-1].strip()
        a=random.randrange(5,10)
        #print(f"等待{a}秒")
        time.sleep(a) #等待随机5-10秒一个
        sj = (int(time.mktime(time.localtime(time.time()))))
        sj13=random.randrange(100,333)
        sj = f"{sj}{sj13}"  #13位时间戳
        #print("时间戳====",sj)
        
        """
        sj10 = (int(time.mktime(time.localtime(time.time()))))#时间戳
        sj13=random.randrange(100,333)#随礼3位数
        sj13 = f"{sj10}{sj13}"  #13位时间戳组合
######      🆔德管家       ######
        ptmc = "2502"
        chepai2 = urllib.parse.quote(chepai1)
        url_dgjtc1 = f"https://wx.deliyun.cn/apis/pay/park/dly/findParkingCar?vr=26002011"
        headers_dgjtc1 = {
            "Host":"wx.deliyun.cn",
            "Accept":"application/json, text/javascript, */*; q=0.01",
            "X-Requested-With":"XMLHttpRequest",
            "Accept-Language":"zh-CN,zh-Hans;q=0.9",
            "Accept-Encoding":"gzip, deflate, br",
            "Content-Type":"application/x-www-form-urlencoded",
            "Origin":"https://wx.deliyun.cn",
            "User-Agent":"Mozilla/5.0 (iPhone; CPU iPhone OS 18_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Mobile/15E148 MicroMessenger/8.0.49(0x18003112) NetType/WIFI Language/zh_CN",
            "Connection":"keep-alive",
            #"Referer":"https://wx.deliyun.cn/tparking?vr=qR2x4dAwL4cfiRQ5&code=051Desnl2tXG8e4o1Zll2EeMd90DesnP&state=STATE",
            
            "Cookie":f"inPlateNum={chepai2}; HMACCOUNT=E941C203C54AD727; Hm_lpvt_e22158e6b203065ac403b3469770a1d3={sj10}; Hm_lvt_e22158e6b203065ac403b3469770a1d3={sj10}"
        }
        data_dgjtc1 = f"p={chepai1}&u=o_FzsvqMcGXOuEzwnMfbWL0fUOZA"
        try:
            r1 = requests.post(url=url_dgjtc1, headers=headers_dgjtc1, data=data_dgjtc1)
        #r1 = requests.get(url=url_dgjtc1, headers=headers_dgjtc1)
            r1.raise_for_status()
        except:
            print(f"\n请求异常：{chepai}  {ptmc} \n")
        else:
          r11 = r1.text
          dz = re.findall('(?<=punitId\":).*?(?=\})',r11)
          if dz == []:
              with open(rz100, "a", encoding="utf-8") as file:
                  file.write(f"{ptmc}-车牌：{chepai}=={r11}\n\n")
          else:
            dz = dz[0]
            url_dgjtc2 = f"https://wx.deliyun.cn/apis/pay/park/findPlateNumPay?vr=26002011"
            headers_dgjtc2 = {
                "Host":"wx.deliyun.cn",
                "Accept":"application/json, text/javascript, */*; q=0.01",
                "X-Requested-With":"XMLHttpRequest",
                "Accept-Language":"zh-CN,zh-Hans;q=0.9",
                "Accept-Encoding":"gzip, deflate, br",
                "Content-Type":"application/x-www-form-urlencoded",
                "Origin":"https://wx.deliyun.cn",
                "User-Agent":"Mozilla/5.0 (iPhone; CPU iPhone OS 18_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Mobile/15E148 MicroMessenger/8.0.49(0x18003112) NetType/WIFI Language/zh_CN",
                "Connection":"keep-alive",
                "Referer":f"https://wx.deliyun.cn/pay?i={dz}&p={chepai1}&sf=1",
                
                "Cookie":f"inPlateNum={chepai2}; HMACCOUNT=E941C203C54AD727; Hm_lpvt_e22158e6b203065ac403b3469770a1d3={sj10}; Hm_lvt_e22158e6b203065ac403b3469770a1d3={sj10}"
            }
            data_dgjtc2 = f"k=&i={dz}&p={chepai1}&ot=&pc=&cid=0"
            try:
                r2 = requests.post(url=url_dgjtc2, headers=headers_dgjtc2, data=data_dgjtc2)
            #r2 = requests.get(url=url_dgjtc2, headers=headers_dgjtc2)
                r2.raise_for_status()
            except:
                print(f"\n请求异常：{chepai}  {ptmc}\n")
            else:
              r22 = r2.text
              dz = re.findall('(?<=unitName\":\").*?(?=\")',r22)
              if dz == []:
                  print
              else:
                  dz = dz[0]
              dz1 = re.findall('(?<=addr\":\").*?(?=\")',r22)
              if dz1 == []:
                  print
              else:
                  dz1 = dz1[0]
              sj = re.findall('(?<=inTime\":\").*?(?=\")',r22)
              if sj == []:
                  sj = "时间未知"
              else:
                  sj = sj[0]
              tl = re.findall('(?<=parkTime\":).*?(?=\,)',r22)
              je = re.findall('(?<=plateNumPic\":\").*?(?=\")',r22)
              if tl == []:
                  tl = "时间未知"
              else:
                tl = tl[0]
                # 秒数  转换?天?小时?分钟?秒
                tl = int(tl)#字符串 转换数字 
                # 秒数  转换?天?小时?分钟?秒
                m, s = divmod(tl, 60)#变量秒数,秒数
                h, m = divmod(m, 60)#转换分钟数
                d, h = divmod(h, 24)#转换天数+小时
                tl = f"{d}天{h}时{m}分{s}秒"
              if je == []:
                je = "未知"
              else:
                je = je[0]
              text = f"平台：{ptmc}\n车牌：{chepai}\n地址：{dz}\n地址：{dz1}\n入场：{sj}\n停留：{tl}\n照片：{je}\n\n"
              print(text)
              检测结果 = 发送检测(text, f"{ptmc}  {chepai}  {sj}")
              if 检测结果:
                 print(检测结果)
              
    
        sj = (int(time.mktime(time.localtime(time.time()))))
        sj13=random.randrange(100,333)
        sj = f"{sj}{sj13}"  #13位时间戳
        #print("时间戳====",sj)
######     团子        ######
        ptmc = "2503"
        url_tuanzitc1 = f"http://wechat.tdzntech.com/cloudparkapi/api/queryPlateList"
        headers_tuanzitc1 = {
            "Host":"wechat.tdzntech.com",
            "Accept":"*/*",
            "X-Requested-With":"XMLHttpRequest",
            "Accept-Language":"zh-CN,zh-Hans;q=0.9",
            "Accept-Encoding":"gzip, deflate",
            "Content-Type":"application/x-www-form-urlencoded; charset=UTF-8",
            "Origin":"http://wechat.tdzntech.com",
            "User-Agent":"Mozilla/5.0 (iPhone; CPU iPhone OS 18_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Mobile/15E148 MicroMessenger/8.0.49(0x18003112) NetType/WIFI Language/zh_CN",
            "Connection":"keep-alive",
            "Referer":"http://wechat.tdzntech.com/cloudparkapi/wechat/wechatac?code=051BKFml2Zxene4EvJol2YTy9e1BKFmA&state=tdzn_vehicle",
            
            "Cookie":"JSESSIONID=328F3BB22B991DB7E288109D080D7834; SERVERID=a18c9ef7e6f09dfe0e3bb19bc7b1871f|1729243735|1729243735"
        }
        data_tuanzitc1 = f"uid=1702498&openid=oYk3m59dVSi3iOTdHpaCWhpv7LyI"
        try:
            r1 = requests.post(url=url_tuanzitc1, headers=headers_tuanzitc1, data=data_tuanzitc1)
            #r1 = requests.get(url=url_tuanzitc1, headers=headers_tuanzitc1)
            r1.raise_for_status()
        except:
            print(f"\n请求异常：{chepai}  {ptmc}\n{r1.text}\n")
        else:
            r11 = r1.text
            chepai2 = urllib.parse.quote(chepai1)
            url_tuanzitc2 = f"http://wechat.tdzntech.com/cloudparkapi/wechat/topay_temp?plateNumber={chepai2}&ecode=tdzn&openid=oYk3m59dVSi3iOTdHpaCWhpv7LyI&uid=1702498&appid=wx888d11c9cef78d19&tv=vs"
            headers_tuanzitc2 = {
                "Host":"wechat.tdzntech.com",
                "Cookie":"JSESSIONID=725FC2FC895045661932F776E0A0CBDE; SERVERID=33612f18de4eee201546547b1ddb016b|1729240518|1729240511",
                "Connection":"keep-alive",
                "Upgrade-Insecure-Requests":"1",
                "Accept":"text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
                "User-Agent":"Mozilla/5.0 (iPhone; CPU iPhone OS 18_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Mobile/15E148 MicroMessenger/8.0.49(0x18003112) NetType/4G Language/zh_CN",
                "Referer":"http://wechat.tdzntech.com/cloudparkapi/wechat/wechatac?code=081xwTml2zqBoe45Qhml2EhqAr3xwTmh&state=tdzn_vehicle",
                "Accept-Language":"zh-CN,zh-Hans;q=0.9",
                "Accept-Encoding":"gzip, deflate"
            }
            try:
                #r2 = requests.post(url=url_tuanzitc2, headers=headers_tuanzitc2, json=data_tuanzitc2)
                r2 = requests.get(url=url_tuanzitc2, headers=headers_tuanzitc2)
                r2.raise_for_status()
            except:
                print(f"\n请求异常：{chepai}  {ptmc}\n{r2.text}\n")
            else:
                r22 = r2.text
                dz = re.findall('<span  class="am-text-primary am-text-lg"   >(.*?)</span>', r22, re.S)
                if dz == []:
                    with open(rz100, "a", encoding="utf-8") as file:
                        file.write(f"{ptmc}-车牌：{chepai}=={r22}\n\n")
                else:
                    dz = dz[0]
                    zh = re.findall('<span class="am-list-item-hd" style="padding: 0; color:#292929;">(.*?)</span>', r22, re.S)
                    if zh == []:
                        zh = "未知"
                    else:
                        sj = zh[1]
                    tl = zh[-1]
                    text = f"平台：{ptmc}\n车牌：{chepai}\n地址：{dz}\n入场：{sj}\n停留：{tl}\n\n"#"
                    print(text)
                    检测结果 = 发送检测(text, f"{ptmc}  {chepai}  {sj}")
                    if 检测结果:
                        print(检测结果)
                    
        """
        sj = (int(time.mktime(time.localtime(time.time()))))
        sj13=random.randrange(100,333)
        sj = f"{sj}{sj13}"  #13位时间戳
        #print("时间戳====",sj)
###         🆔Hi p车           #####  
        ptmc = "2504"
        url_hip = f"https://toc.sunsea.net/payment/orderWithCoupons?plateNumber={chepai1}&payScene=SS_WE_P&coupons="
        headers_hip = {
          "Host":"toc.sunsea.net",
          "Sec-Fetch-Site":"same-site",
          "Accept-Language":"zh-CN,zh-Hans;q=0.9",
          "Accept-Encoding":"gzip, deflate",
          "Sec-Fetch-Mode":"cors",
          "token":"token",
          "Origin":"https://member.sunsea.net",
          "User-Agent":"Mozilla/5.0 (iPhone; CPU iPhone OS 17_3 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Mobile/15E148 MicroMessenger/8.0.47(0x18002f2c) NetType/WIFI Language/zh_CN",
          "Referer":"https://member.sunsea.net/",
          "Connection":"keep-alive",
          "consumerId":"c24f46d9bddb431f9727ca1b9adf39ee",
          "Accept":"*/*",
          "Sec-Fetch-Dest":"empty"
        }
        try:
            r1 = requests.get(url=url_hip, headers=headers_hip)
            r1.raise_for_status()
        except:
            print(f"\n请求异常：{chepai}  {ptmc} \n")
        else:
          r11 = r1.text
          #print(r11)
          dz = re.findall(f'(?<=parkName\":).*?(?=\,)',r11)
          sj = re.findall(f'(?<=inDt\":).*?(?=\,)',r11)
          if dz == []:
              print
          else:
              dz = dz[0]
          if sj == []:
              sj ="时间未知"
          else:
              sj = sj[0]
          #print(f"地址{dz}   时间{sj}")
          if dz == 'null':
              with open(rz100, "a", encoding="utf-8") as file:
                  file.write(f"hip停车-车牌：{chepai}=={r11}\n\n")
              #print("hip停车",r11,"\n")
          else:
            if dz == []:
                print
            else:
              #print("已在场",r11)
              text = f"平台：{ptmc}\n车牌：{chepai}\n地址：{dz}\n入场：{sj}\n\n"
              print(text)
              检测结果 = 发送检测(text, f"{ptmc}  {chepai}  {sj}")
              if 检测结果:
                  print(检测结果)
        """
######       汇九川      ######
        ptmc = "汇九川"
        vehicle = chepai
        url = f'http://p.hjcpay.com/p2/queryCarNumber.cmd'
        headers = {
            'Host': 'p.hjcpay.com',
            'User-Agent': uatou[random.randrange(0,585)].strip(),
            'Accept': 'application/json, text/plain, */*',
            'Referer': 'http://p.hjcpay.com/p2/',
            'Origin': 'http://p.hjcpay.com',
            'Accept-Language': 'zh-CN,zh-Hans;q=0.9',
            'Priority': 'u=3, i',
            'Accept-Encoding': 'gzip, deflate',
            'Connection': 'keep-alive'
        }
        files = {
           "carNumber": (None, vehicle.encode("utf-8"), "text/plain; charset=utf-8")
        }
        try:
            data = requests.post(url=url, headers=headers, files=files)
            data.raise_for_status()
        except:
            print(f"\n请求异常：汇九川")#{chepai}  {ptmc}\n")
        else:
            data = data.text
            #print(f"汇九川\n{vehicle}{data}")
            if "parkName" not in data:
                with open(rz100, "a", encoding="utf-8") as file:
                    file.write(f"{ptmc}-车牌：{chepai}=={data}\n\n")
            else:
                inTime = re.findall(r'"startTime"\s*:\s*"([^"]+)"', data)
                parkName = re.findall(r'"parkName"\s*:\s*"([^"]+)"', data)
                stopTime = re.findall(r'"consumedTime"\s*:\s*([^,]+)', data)
                beizhu = re.findall(r'"price"\s*:\s*([^,]+)', data)
                
                inTime = inTime[0] if inTime else "未知时间"
                parkName = parkName[0] if parkName else "未知车场"
                stopTime = 时分(int(stopTime[0])) if stopTime else "未知停留"
                beizhu = f'{beizhu[0]}元' if beizhu else "未知备注"
                data = re.findall(r'"\s*:\s*"([^"]+)"', data)
                
                text = f"平台：{ptmc}\n车牌：{chepai}\n地址：{parkName}\n入场：{inTime}\n停留：{stopTime}\n备注：{beizhu}\n全部记录：\n{data}\n"
                print(text)
                检测结果 = 发送检测(text, f"{ptmc}  {chepai}  {inTime}")
                if 检测结果:
                    print(检测结果)
        """
######       派停      ######
        ptmc = "派停"
        vehicle = chepai
        openidyzm =  f"oC" + "".join(random.choices("1234567890abcdefghjklmnABCDEFGHJKLMNPQS", k=26))
        traceyzm =  "".join(random.choices("123456789abcdefghjklmn", k=8))
        url = f'https://www.airenche.com/pub/monthPayQuery?tk=1376728707&carno={urllib.parse.quote(vehicle)}'
        headers = {
            'Host': 'www.airenche.com',
            'Connection': 'keep-alive',
            'content-type': 'application/json',
            'cookie': f'openid={openidyzm}; skey=54794ba8c55e4d4210320610159dbba1; trace={traceyzm}',
            'Accept-Encoding': 'gzip,compress,br,deflate',
            'User-Agent': uatou[random.randrange(0,585)].strip(),
            'Referer': 'https://servicewechat.com/wxae35d59c6ee3e8ac/61/page-frame.html',
        }
        
        try:
            data = requests.get(url=url, headers=headers)
            data.raise_for_status()
        except:
            print(f"\n请求异常：派停")#{chepai}  {ptmc}\n")
        else:
            data = data.text
            #print(f"派停\n{vehicle}{data}")
            if "sitename" not in data:
                with open(rz100, "a", encoding="utf-8") as file:
                    file.write(f"{ptmc}-车牌：{chepai}=={data}\n\n")
            else:
                inTime = re.findall(r'"starttime"\s*:\s*([^,]+)', data)
                parkName = re.findall(r'"sitename"\s*:\s*"([^"]+)"', data)
                stopTime = re.findall(r'"endtime"\s*:\s*([^,]+)', data)
                beizhu = re.findall(r'"name"\s*:\s*"([^"]+)"', data)
                beizhu1 = re.findall(r'"sid"\s*:\s*"([^"]+)"', data)
                zhengti = ""
                if beizhu1 != []:
                    url = f'https://www.airenche.com/carshop/SiteGetInfo?tk=1376728707&sid={beizhu1[0]}'
                    headers = {
                        'Host': 'www.airenche.com',
                        'Connection': 'keep-alive',
                        'content-type': 'application/json',
                        'cookie': f'openid={openidyzm}; skey=54794ba8c55e4d4210320610159dbba1; trace={traceyzm}',
                        'Accept-Encoding': 'gzip,compress,br,deflate',
                        'User-Agent': uatou[random.randrange(0,585)].strip(),
                        'Referer': 'https://servicewechat.com/wxae35d59c6ee3e8ac/61/page-frame.html',
                    }
                    
                    try:
                        data = requests.get(url=url, headers=headers)
                        data.raise_for_status()
                    except:
                        print(f"\n请求异常：派停")#{chepai}  {ptmc}\n")
                    else:
                        data = data.text
                        otheraddr = re.findall(r'"otheraddr"\s*:\s*"([^"]+)"', data)
                        Name = re.findall(r'"Name"\s*:\s*"([^"]+)"', data)
                        longitude = re.findall(r'"longitude"\s*:\s*([^,]+)', data)
                        latitude = re.findall(r'"latitude"\s*:\s*([^}]+)', data)
                        latitude = latitude[0] if latitude else "未知纬度"
                        longitude = longitude[0] if longitude else "未知经度"
                        otheraddr = otheraddr[0] if otheraddr else "未知地址"
                        for i in range(len(Name)):
                            zhengti = f'{zhengti}{Name[i]}'
                        zhengti = f'{zhengti}{otheraddr}\n经纬：https://uri.amap.com/marker?markers={longitude},{latitude}&src=uriapi&innersrc=uriapi'
                        #print(zhengti)
                
                inTime = inTime[0] if inTime else 0
                parkName = parkName[0] if parkName else "未知车场"
                stopTime = stopTime[0] if stopTime else 0
                beizhu = beizhu[0] if beizhu else "未知备注"
                
                text = f"平台：{ptmc}\n车牌：{chepai}\n地址：{parkName}\n入场：{datetime.datetime.fromtimestamp(int(inTime))}\n停留：月租到期{datetime.datetime.fromtimestamp(int(stopTime))}\n备注：{beizhu}\n全部记录：\n{zhengti}\n"
                print(text)
                检测结果 = 发送检测(text, f"{ptmc}  {chepai}  {datetime.datetime.fromtimestamp(int(inTime))}")
                if 检测结果:
                    print(检测结果)
    print(f"第25  综合延时5-10秒4{xhcs}遍运行结束,等待{xhjg}秒继续")
    time.sleep(xhjg)
  print(f"第25  综合延时5-10秒4结束")
def xc26():
  
  xhcs = 0   #循环次数
  xhjg = xhjg1 * 60#设置分钟数
  for i in range(xhzs):  #循环次数设置
    xhcs = xhcs + 1
    for chepai in 列表车牌:
        chepai1 = urllib.parse.quote(chepai)
        #a=random.randrange(1,3)
        #time.sleep(a)#强制等待
        with open(TZrz0, "r", encoding="utf-8") as tzrz:
            tzrz = tzrz.readlines()[-1].strip()
            if tzrz == "停止":
                sys.exit()#停止运行
            while tzrz == "暂停":
                time.sleep(60)
                with open(TZrz0, "r", encoding="utf-8") as tzrz:
                    tzrz = tzrz.readlines()[-1].strip()
        a=random.randrange(15,20)
        #print(f"等待{a}秒")
        time.sleep(a) #等待随机5-10秒一个
        sj10 = (int(time.mktime(time.localtime(time.time()))))#时间戳
        sj13=random.randrange(100,333)#随礼3位数
        sj13 = f"{sj10}{sj13}"  #13位时间戳组合
######    朝阳停车         ######
        ptmc = "1006"
        url_cytc1 = f"http://public.cytc.juyng.com:9000/o/plate?plateNumber={chepai1}"
        headers_cytc1 = {
            "Host":"public.cytc.juyng.com:9000",
            "Origin":"http://public.cytc.juyng.com",
            "Accept-Encoding":"gzip, deflate",
            "Connection":"keep-alive",
            "Accept":"*/*",
            "User-Agent":"Mozilla/5.0 (iPhone; CPU iPhone OS 17_6_1 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Mobile/15E148 MicroMessenger/8.0.49(0x18003112) NetType/4G Language/zh_CN",
            "Accept-Language":"zh-CN,zh-Hans;q=0.9",
            "Referer":"http://public.cytc.juyng.com/",
            "token":cytcyzm
        }
        #r1 = requests.post(url=url_cytc1, headers=headers_cytc1, json=data_cytc1)
        try:
            r1 = requests.get(url=url_cytc1, headers=headers_cytc1)
            r1.raise_for_status()
        except:
            print(f"\n请求异常：{chepai}  {ptmc} \n")
        else:
          r11 = r1.text
          #print(r11)
          msg = re.findall('(?<=msg\":).*?(?=\,)',r11)
          if msg == []:
              print
          else:
              msg = msg[0]
          if msg == "null":
              print
          else:
              text = f"=朝阳TC  stop={chepai}需要更新导致xc26所有全部停止"
              问题结果 = 发送问题(text)
              if 问题结果:
                print(问题结果)
              sys.exit()#停止运行
          dz = re.findall('(?<=parkingName\":\").*?(?=\")',r11)
          if dz == []:
              with open(rz100, "a", encoding="utf-8") as file:
                  file.write(f"{ptmc}-车牌：{chepai}=={r11}\n\n")
          else:
            dz = dz[0]
            sj = re.findall('(?<=entryTime\":\").*?(?=\")',r11)
            if sj == []:
                sj = "时间未知"
            else:
                sj = sj[0]
            tl = re.findall('(?<=parkingTime\":\").*?(?=\")',r11)
            if tl == []:
                print
            else:
                tl = tl[0]
            je = re.findall('(?<=realFee\":\").*?(?=\")',r11)
            if je == []:
                je = "未知金额"
            else:
                je = je[0]
            text = f"平台：{ptmc}\n车牌：{chepai}\n地址：{dz}\n入场：{sj}\n停留：{tl}\n金额：{je}\n\n"
            print(text)
            检测结果 = 发送检测(text, f"{ptmc}  {chepai}  {sj}")
            if 检测结果:
                print(检测结果)
        """
        sj = (int(time.mktime(time.localtime(time.time()))))
        sj13=random.randrange(100,333)
        sj = f"{sj}{sj13}"  #13位时间戳

######       北京停车      ######
        ptmc = "2601"
        jd = []
        wd = []
        dz1 = []
        dz2 = []
        cpsl = len(chepai)#车牌数量长度
        if cpsl == 7:
            cpys = 1#蓝牌
        if cpsl == 8:
            cpys = 6#绿牌
        url_bjtc1 = f"https://parkpro.bj-jtjt.cn/mini/park/car/getParkingCarByCarNo"
        headers_bjtc1 = {
            "Host":"parkpro.bj-jtjt.cn",
            "Connection":"keep-alive",
            
            "content-type":"application/json",
            "isCheck":"1",
            "Accept-Encoding":"gzip,compress,br,deflate",
            "User-Agent":"Mozilla/5.0 (iPhone; CPU iPhone OS 18_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Mobile/15E148 MicroMessenger/8.0.49(0x18003112) NetType/WIFI Language/zh_CN",
        }
        data_bjtc1 = {
            "carNo":chepai,
            "carType":cpys,
        }
        try:
            r1 = requests.post(url=url_bjtc1, headers=headers_bjtc1, json=data_bjtc1)
            #r1 = requests.get(url=url_bjtc1, headers=headers_bjtc1)
            r1.raise_for_status()
        except:
            print(f"\n1请求异常：{chepai}  {ptmc}\n")
        else:
            r11 = r1.text
            #print(r11)
            dz = re.findall('(?<=parkName\":\").*?(?=\")',r11)
            if dz == []:
                with open(rz100, "a", encoding="utf-8") as file:
                    file.write(f"{ptmc}-车牌：{chepai}=={r11}\n\n")
            else:
                dz = dz[0]
                tl = re.findall('(?<=serialno\":\").*?(?=\")',r11)
                if tl == []:
                    tl = "未知"
                else:
                    tl = tl[0]
                je = re.findall('(?<=parkCode\":\").*?(?=\")',r11)
                if je == []:
                    je = "未知"
                else:
                    je = je[0]
                url_bjtc2 = f"https://parkpro.bj-jtjt.cn/mini/order/pay/getPayDetail"
                headers_bjtc2 = {
                    "Host":"parkpro.bj-jtjt.cn",
                    "Connection":"keep-alive",
                    
                    "content-type":"application/json",
                    "isCheck":"1",
                    "Accept-Encoding":"gzip,compress,br,deflate",
                    "User-Agent":"Mozilla/5.0 (iPhone; CPU iPhone OS 18_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Mobile/15E148 MicroMessenger/8.0.49(0x18003112) NetType/WIFI Language/zh_CN",
                }
                data_bjtc2 = {
                    "serialno":tl,
                    "carNo":chepai,
                    "carType":cpys,
                    "parkCode":je,
                }
                try:
                    r2 = requests.post(url=url_bjtc2, headers=headers_bjtc2, json=data_bjtc2)
                    #r2 = requests.get(url=url_bjtc2, headers=headers_bjtc2)
                    r2.raise_for_status()
                except:
                    print(f"\n2请求异常：{chepai}  {ptmc}\n")
                else:
                    r22 = r2.text
                    #print(r22)
                    tl = re.findall('(?<=parkTimeString\":\").*?(?=\")',r22)
                    if tl != []:
                        tl = tl[0]
                    je = re.findall('(?<=inphoto\":\").*?(?=\")',r22)
                    if je != []:
                        je = je[0]
                    xz = re.findall('(?<=chargeReason\":\").*?(?=\")',r22)
                    if xz != []:
                        xz = xz[0]
                    sj = re.findall('(?<=intime\":\").*?(?=\")',r22)
                    if sj == []:
                        sj = "未知"
                    else:
                        sj = sj[0]
                    url_bjtc3 = f"https://seaway.bj-jtjt.cn/tdMap/query"
                    headers_bjtc3 = {
                        "Host":"seaway.bj-jtjt.cn",
                        "Connection":"keep-alive",
                        
                        "content-type":"application/json; charset=utf-8",
                        "Accept-Encoding":"gzip,compress,br,deflate",
                        "User-Agent":"Mozilla/5.0 (iPhone; CPU iPhone OS 18_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Mobile/15E148 MicroMessenger/8.0.49(0x18003112) NetType/4G Language/zh_CN",
                        #"Referer":"https://servicewechat.com/wx646c896b307f4e10/27/page-frame.html"
                    }
                    data_bjtc3 = {
                        "name":dz
                    }
                    try:
                        r3 = requests.post(url=url_bjtc3, headers=headers_bjtc3, json=data_bjtc3)
                        #r3 = requests.get(url=url_bjtc3, headers=headers_bjtc3)
                        r3.raise_for_status()
                    except:
                        print(f"\n3请求异常：{chepai}  {ptmc}\n")
                    else:
                        r33 = r3.text
                        #print(r33)
                        jd = re.findall('(?<="lon\":).*?(?=,)',r33)
                        wd = re.findall('(?<="lat\":).*?(?=})',r33)
                        if jd != []:
                            jd = jd[0]
                        if wd != []:
                            wd = wd[0]
                            #print(f"{jd},{wd}")
                            url_bjtc4 = f"https://seaway.bj-jtjt.cn/miniPrograms/findParkByLocationListFromMiniPrograms"
                            headers_bjtc4 = {
                                "Host":"seaway.bj-jtjt.cn",
                                "Connection":"keep-alive",
                                
                                "content-type":"application/json; charset=utf-8",
                                "Accept-Encoding":"gzip,compress,br,deflate",
                                "User-Agent":"Mozilla/5.0 (iPhone; CPU iPhone OS 18_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Mobile/15E148 MicroMessenger/8.0.49(0x18003112) NetType/4G Language/zh_CN",
                                "Referer":"https://servicewechat.com/wx646c896b307f4e10/27/page-frame.html"
                            }
                            data_bjtc4 = {
                                "parkLon":jd,
                                "parkLoc":wd,
                                "range":"3",
                                "page":1,
                                "size":10,
                                "orderType":"01",
                                "parkType":""
                            }
                            try:
                                r4 = requests.post(url=url_bjtc4, headers=headers_bjtc4, json=data_bjtc4)
                                #r4 = requests.get(url=url_bjtc4, headers=headers_bjtc4)
                                r4.raise_for_status()
                            except:
                                print(f"\n4请求异常：{chepai}  {ptmc}\n")
                            else:
                                r44 = r4.text
                                #print(r44)
                                jd = re.findall('(?<=parkLon\":\").*?(?=\")',r44)
                                wd = re.findall('(?<=parkLac\":\").*?(?=\")',r44)
                                if jd != []:
                                    jd = jd[0]
                                if wd != []:
                                    wd = wd[0]
                                dz1 = re.findall('(?<=parkAddress\":\").*?(?=\")',r44)
                                if dz1 != []:
                                    dz1 = dz1[0]
                    url_bjtc5 = f"https://parkpro.bj-jtjt.cn/sharecar/getShareParkingList"
                    headers_bjtc5 = {
                        "Host":"parkpro.bj-jtjt.cn",
                        "Connection":"keep-alive",
                        
                        "content-type":"application/json",
                        "Accept-Encoding":"gzip,compress,br,deflate",
                        "User-Agent":"Mozilla/5.0 (iPhone; CPU iPhone OS 18_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Mobile/15E148 MicroMessenger/8.0.49(0x18003112) NetType/WIFI Language/zh_CN",
                        
                    }
                    data_bjtc5 = {
                        "parkcode":"",
                        "parkname":dz,
                        "pageNum":1,
                        "pageSize":10,
                        "type":1,
                        "isOnlineShare":1,
                        "nightParkBag":"",
                        "directionType":1,
                    }
                    try:
                        r5 = requests.post(url=url_bjtc5, headers=headers_bjtc5, json=data_bjtc5)
                        #r5 = requests.get(url=url_bjtc5, headers=headers_bjtc5)
                        r5.raise_for_status()
                    except:
                        print(f"\n5请求异常：{chepai}  {ptmc}\n")
                    else:
                        r55 = r5.text
                        #print(r55)
                        dz2 = re.findall('(?<=address\":\").*?(?=\")',r55)
                        if dz2 != []:
                            dz2 = dz[0]
                    text = f"平台：{ptmc}\n车牌：{chepai}  性质：{xz}\n地址：{dz}\n地址：{dz1}\n地址：{dz2}\n入场：{sj}\n停留：{tl}\n经纬度：{jd},{wd}\n照片：{je}\n\n"
                    print(text)
                    检测结果 = 发送检测(text, f"{ptmc}  {chepai}  {sj}")
                    if 检测结果:
                        print(检测结果)
        """
    print(f"第26  延时15秒{xhcs}遍运行结束,等待{xhjg}秒继续")
    time.sleep(xhjg)
  print(f"第26  延时15秒结束")


                        
    
def main():
    if qkxc0 == '':
        thread0 = threading.Thread(target=xc0)
    thread1 = threading.Thread(target=xc1)
    thread2 = threading.Thread(target=xc2)
    #thread3 = threading.Thread(target=xc3)
    thread4 = threading.Thread(target=xc4)
    thread5 = threading.Thread(target=xc5)
    thread6 = threading.Thread(target=xc6)
    thread7 = threading.Thread(target=xc7)
    thread8 = threading.Thread(target=xc8)
    thread9 = threading.Thread(target=xc9)
    thread10 = threading.Thread(target=xc10)
    thread11 = threading.Thread(target=xc11)
    thread12 = threading.Thread(target=xc12)
    thread13 = threading.Thread(target=xc13)
    thread14 = threading.Thread(target=xc14)
    thread15 = threading.Thread(target=xc15)
    thread16 = threading.Thread(target=xc16)
    thread17 = threading.Thread(target=xc17)
    thread18 = threading.Thread(target=xc18)
    thread19 = threading.Thread(target=xc19)
    thread20 = threading.Thread(target=xc20)
    thread21 = threading.Thread(target=xc21)
    thread22 = threading.Thread(target=xc22)
    thread23 = threading.Thread(target=xc23)
    thread24 = threading.Thread(target=xc24)
    thread25 = threading.Thread(target=xc25)
    thread26 = threading.Thread(target=xc26)
    #thread27 = threading.Thread(target=xc27)
    #thread28 = threading.Thread(target=xc28)
    if qkxc0 == '':
        thread0.start()
    thread1.start()
    thread2.start()
    #thread3.start()
    thread4.start()
    thread5.start()
    thread6.start()
    thread7.start()
    thread8.start()
    thread9.start()
    thread10.start()
    thread11.start()
    thread12.start()
    thread13.start()
    thread14.start()
    thread15.start()
    thread16.start()
    thread17.start()
    thread18.start()
    thread19.start()
    thread20.start()
    thread21.start()
    thread22.start()
    thread23.start()
    thread24.start()
    thread25.start()
    thread26.start()
    #thread27.start()
    #thread28.start()
    if qkxc0 == '':
        thread0.join()
    thread1.join()
    thread2.join()
    #thread3.join()
    thread4.join()
    thread5.join()
    thread6.join()
    thread7.join()
    thread8.join()
    thread9.join()
    thread10.join()
    thread11.join()
    thread12.join()
    thread13.join()
    thread14.join()
    thread15.join()
    thread16.join()
    thread17.join()
    thread18.join()
    thread19.join()
    thread20.join()
    thread21.join()
    thread22.join()
    thread23.join()
    thread24.join()
    thread25.join()
    thread26.join()
    #thread27.join()
    #thread28.join()
    if qkxc0 == '':
        with open(rz100, "w+", encoding="utf-8") as file:
            file.write(' ')#完成后清除
    os.remove(TZrz0)
if __name__ == "__main__":
    main()