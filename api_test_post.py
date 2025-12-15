import requests
import json
import time
from requests.packages.urllib3.exceptions import InsecureRequestWarning

# ปิดการแจ้งเตือน InsecureRequestWarning
requests.packages.urllib3.disable_warnings(InsecureRequestWarning)

## ======================================================================
## 🛑 ส่วนที่ต้องแก้ไข (DYNAMIC PARAMETERS)
## ======================================================================

# 1. ข้อมูลใน Cookie (ต้องเป็นค่าล่าสุดจากเบราว์เซอร์)
# **สำคัญมาก:** ถ้าค่านี้หมดอายุ จะได้ 401
LATEST_COOKIE = "XXXXXXX"

# 2. ข้อมูล authURL (ต้องเป็นค่าล่าสุดจากเบราว์เซอร์)
LATEST_AUTH_URL = "XXXXXXX"

# 3. รหัส PIN ที่ต้องการทดสอบ (ค่านี้จะเปลี่ยนถ้าใช้ลูป)
PIN_TO_TEST = "0000" 

# 4. (ไม่บังคับ แต่ควรมี) Headers ที่จำเป็นเพิ่มเติมเพื่อเลียนแบบเบราว์เซอร์
# ค่าเหล่านี้มักไม่เปลี่ยนบ่อยนัก แต่การใส่จะช่วยลดการถูกปฏิเสธ
DYNAMIC_HEADERS = {
    # ค่าเหล่านี้มาจากตัวอย่าง F12 ของคุณ
    "sec-ch-ua": "\"Chromium\";v=\"142\", \"Google Chrome\";v=\"142\", \"Not_A Brand\";v=\"99\"",
    "sec-ch-ua-mobile": "?0",
    "sec-ch-ua-platform": "\"Windows\"",
    "x-XXXXXXX.esn": "XXXXXXX",
    "x-XXXXXXX.request.id": f"python-{int(time.time()*1000)}", # ใส่ค่าที่ไม่ซ้ำกัน
    "x-XXXXXXX.uiversion": "XXXXXXX",
}

## ======================================================================
## 1. กำหนด URL และ Headers (STATIC CONFIG)
## ======================================================================

URL = "https://www.XXXXXXX.com/nq/website/memberapi/release/profileLock"

# Headers พื้นฐาน (ส่วนใหญ่ไม่เปลี่ยนแปลง)
BASE_HEADERS = {
    "Accept": "application/json, text/javascript, */*",
    "Accept-Encoding": "gzip, deflate, br, zstd",
    "Accept-Language": "th-TH,th;q=0.9",
    "Content-Type": "application/json", 
    "Origin": "https://www.XXXXXXX.com", 
    "Referer": "https://www.XXXXXXX.com/browse", 
    "User-Agent": "XXXXXXX",
}

# รวม Headers ทั้งหมดเข้าด้วยกัน
HEADERS = {
    **BASE_HEADERS,
    **DYNAMIC_HEADERS,
    "Cookie": LATEST_COOKIE,
}


## ======================================================================
## 2. กำหนด Payload
## ======================================================================

PAYLOAD = {
    "action": "verify",
    "authURL": LATEST_AUTH_URL,
    "guid": "XXXXXXX",
    "pin": PIN_TO_TEST 
}


## ======================================================================
## 3. ฟังก์ชันสำหรับรันการทดสอบ
## ======================================================================

def run_single_test(url, headers, payload):
    print(f"กำลังยิง POST API ไปยัง: {url}")
    print("-" * 50)
    print(f"PIN ที่ใช้: {payload['pin']}")

    try:
        response = requests.post(
            url, 
            headers=headers, 
            json=payload, 
            verify=False 
        )

        print("-" * 50)
        print(f"✅ การทดสอบเสร็จสมบูรณ์")
        print(f"Status Code ที่ได้รับ: {response.status_code}")
        print("-" * 50)
        
        try:
            json_response = response.json()
            print("Response (JSON):")
            print(json.dumps(json_response, indent=4))
        except requests.exceptions.JSONDecodeError:
            print("Response (Text):")
            print(response.text)

    except requests.exceptions.ConnectionError as e:
        print("-" * 50)
        print(f"❌ เกิดข้อผิดพลาดในการเชื่อมต่อ")
        print(f"รายละเอียด: {e}")
    except Exception as e:
        print("-" * 50)
        print(f"❌ เกิดข้อผิดพลาดที่ไม่คาดคิด: {e}")


if __name__ == "__main__":
    run_single_test(URL, HEADERS, PAYLOAD)