# API Testing Script (Profile Lock)

โปรเจกต์นี้เป็นสคริปต์ Python สำหรับทดสอบการยิง POST API ไปยัง Endpoint ที่ใช้ในการจัดการ Profile Lock โดยจำลอง Request Headers และ Payload จากการทำงานจริง

## 🚀 การเริ่มต้น (Getting Started)

ทำตามขั้นตอนด้านล่างเพื่อติดตั้ง Environment และรันสคริปต์

### 1. ข้อกำหนดเบื้องต้น (Prerequisites)

* ติดตั้ง Python (เวอร์ชัน 3.x แนะนำ)

### 2. การติดตั้ง (Installation)

แนะนำให้ใช้ Virtual Environment เพื่อแยก Dependencies ของโปรเจกต์นี้ออกจากระบบหลัก

1.  **สร้าง Environment เสมือน (Virtual Environment):**

    #### สำหรับ Windows
    ```bash
    python -m venv venv
    ```

    #### สำหรับ Mac/Linux
    ```bash
    python3 -m venv venv
    ```

2.  **เปิดใช้งาน Environment:**
    #### สำหรับ Mac/Linux
     ```bash
    source venv/bin/activate
    ```

    #### สำหรับ Windows (Command Prompt)
     ```bash
    venv\Scripts\activate
    ```

    #### สำหรับ Windows (PowerShell)
     ```bash
    .\venv\Scripts\Activate.ps1
    ```

3.  **ติดตั้ง Dependencies:**

    ติดตั้งไลบรารีที่จำเป็นทั้งหมดจากไฟล์ `requirements.txt` (ซึ่งประกอบด้วย `requests`)

    ```bash
    pip install -r requirements.txt
    ```

## วิธีการตั้งค่าข้อมูล

เมื่อติดตั้งเสร็จสมบูรณ์แล้ว สามารถแก้ไขโค๊ดได้ดังนี้

1. **LATEST_COOKIE**
    * ใส่ข้อมูล Cookie ล่าสุด
2. **LATEST_AUTH_URL**
    * ใส่ข้อมูล Auth URL ล่าสุด
3. **DYNAMIC_HEADERS**
    * ใส่ข้อมูล Header ล่าสุด (จำลองเป็น Browser)
    * แทนที่ข้อมูล "x-XXXXXXX.esn": "",
    * แทนที่ข้อมูล "x-XXXXXXX.uiversion": "",
4. **GUID_VALUE**
    * ใส่ข้อมูล GUID_VALUE
5. **URL**
    * URL เว็บของเรา เช่น `http://localhost:5001/`
6. **BASE_HEADERS**
    * ใส่ข้อมูล Header ล่าสุด
    * แทนที่ข้อมูล "Origin": "http://localhost:5001", 
    * แทนที่ข้อมูล "Referer": "http://localhost:5001/browse", 
    * แทนที่ข้อมูล "User-Agent": "XXXXXXX",
7. **HEADERS["x-XXXXXXX.request.id"]**
    * แทนที่ข้อมูล HEADERS["x-XXXXXXX.request.id"]


## ⚙️ วิธีการรันสคริปต์ (Running the Script)

เมื่อติดตั้งเสร็จสมบูรณ์ และแก้ไขข้อมูลแล้ว คุณสามารถรันสคริปต์ทดสอบได้ทันที

1.  **ตรวจสอบการตั้งค่า:**
    * โปรดตรวจสอบ `URL` ว่าชี้ไปยัง Endpoint ที่ถูกต้อง
    * โปรดตรวจสอบ `PAYLOAD` ว่ามีข้อมูลที่ใช้ทดสอบครบถ้วนและถูกต้อง

2.  **รันสคริปต์:**

    สำหรับการทดสอบกรอกข้อมูลด้วยการพิมพ์
    ```bash
    python pin_typer.py
    ```

    สำหรับการทดสอบยิง API เพียงครั้งเดียว
    ```bash
    python api_test_post.py
    ```

    สำหรับการทดสอบยิง Loop
    ```bash
    python api_loop_post.py
    ```

     ```bash
    python api_loop_post_0000-1000.py 
    ```

    ```bash
    python api_loop_post_1000-2000.py 
    ```

    ```bash
    python api_loop_post_2000-3000.py
    ```

    ```bash
    python api_loop_post_3000-4000.py
    ```

    ```bash
    python api_loop_post_4000-5000.py
    ```

    ```bash
    python api_loop_post_6000-7000.py
    ```

    ```bash
    python api_loop_post_5000-6000.py
    ```

    ```bash
    python api_loop_post_7000-8000.py
    ```

    ```bash
    python api_loop_post_8000-9000.py
    ```

    ```bash
    python api_loop_post_9000-9999.py
    ```


### 💡 สิ่งที่คาดหวัง

สคริปต์จะแสดงผลลัพธ์ต่อไปนี้ใน Console:
* **Status Code:** เช่น `200` (สำเร็จ) หรือ `4xx`/`5xx` (ล้มเหลว)
* **Response:** เนื้อหาที่ได้รับกลับมาจาก API ซึ่งอาจอยู่ในรูปแบบ JSON หรือ Text

---

## 🗑️ การปิดใช้งาน (Deactivate)

เมื่อเสร็จสิ้นการทำงาน คุณสามารถออกจาก Virtual Environment ได้โดย:

```bash
(venv) deactivate
```

## Example
![Example](/images/20251215_01.png)
![Example](/images/20251215_02.png)
![Example](/images/20251215_03.png)
![Example](/images/20251215_04.png)