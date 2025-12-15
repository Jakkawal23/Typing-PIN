# API Testing Script (Profile Lock)

โปรเจกต์นี้เป็นสคริปต์ Python สำหรับทดสอบการยิง POST API ไปยัง Endpoint ที่ใช้ในการจัดการ Profile Lock โดยจำลอง Request Headers และ Payload จากการทำงานจริง

## 🚀 การเริ่มต้น (Getting Started)

ทำตามขั้นตอนด้านล่างเพื่อติดตั้ง Environment และรันสคริปต์

### 1. ข้อกำหนดเบื้องต้น (Prerequisites)

* ติดตั้ง Python (เวอร์ชัน 3.x แนะนำ)

### 2. การติดตั้ง (Installation)

แนะนำให้ใช้ Virtual Environment เพื่อแยก Dependencies ของโปรเจกต์นี้ออกจากระบบหลัก

1.  **สร้าง Environment เสมือน (Virtual Environment):**

    ```bash
    # สำหรับ Windows
    python -m venv venv

    # สำหรับ Mac/Linux
    python3 -m venv venv
    ```

2.  **เปิดใช้งาน Environment:**

    ```bash
    # สำหรับ Mac/Linux
    source venv/bin/activate

    # สำหรับ Windows (Command Prompt)
    venv\Scripts\activate

    # สำหรับ Windows (PowerShell)
    .\venv\Scripts\Activate.ps1
    ```

3.  **ติดตั้ง Dependencies:**

    ติดตั้งไลบรารีที่จำเป็นทั้งหมดจากไฟล์ `requirements.txt` (ซึ่งประกอบด้วย `requests`)

    ```bash
    (venv) pip install -r requirements.txt
    ```

## ⚙️ วิธีการรันสคริปต์ (Running the Script)

เมื่อติดตั้งเสร็จสมบูรณ์แล้ว คุณสามารถรันสคริปต์ทดสอบได้ทันที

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

