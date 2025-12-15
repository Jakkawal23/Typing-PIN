import time
from pynput.keyboard import Controller as KeyboardController
from pynput.mouse import Listener as MouseListener, Button
import sys

# สร้างตัวควบคุมคีย์บอร์ด
keyboard = KeyboardController()

# ตัวแปรสำหรับเก็บพิกัดเมาส์
mouse_position = None

def on_click(x, y, button, pressed):
    """ฟังก์ชันที่จะถูกเรียกเมื่อมีการคลิกเมาส์"""
    global mouse_position
    if pressed and button == Button.left:
        mouse_position = (x, y)
        print(f"✅ บันทึกพิกัดเมาส์แล้วที่: {mouse_position}")
        # หยุด Listener ทันทีหลังจากคลิกซ้าย
        return False 
    return True

def get_user_config():
    """รับค่า PIN เริ่มต้น, PIN สิ้นสุด, และความหน่วงจากผู้ใช้"""
    
    # 1. รับช่วง PIN (เหมือนเดิม)
    while True:
        try:
            start_pin_str = input("👉 ป้อน PIN เริ่มต้น (0000 - 9999): ").strip()
            end_pin_str = input("👉 ป้อน PIN สิ้นสุด (0000 - 9999): ").strip()
            start_pin = int(start_pin_str)
            end_pin = int(end_pin_str)
            
            if 0 <= start_pin <= 9999 and 0 <= end_pin <= 9999:
                break
            else:
                print("❌ PIN ต้องอยู่ในช่วง 0000 ถึง 9999 โปรดลองอีกครั้ง")
        except ValueError:
            print("❌ กรุณาป้อนเป็นตัวเลขเท่านั้น")

    # 2. รับความหน่วงระหว่าง PIN แต่ละตัว (Loop Delay)
    while True:
        try:
            loop_delay = float(input("👉 ป้อนความหน่วง (Delay) ระหว่าง PIN แต่ละตัว (วินาที, เช่น 0.5): ").strip())
            if loop_delay >= 0:
                break
            else:
                print("❌ ความหน่วงต้องเป็นค่าบวก")
        except ValueError:
            print("❌ กรุณาป้อนเป็นตัวเลขเท่านั้น")

    # 3. รับความหน่วงระหว่างการพิมพ์แต่ละหลัก (Character Delay)
    while True:
        try:
            character_delay = float(input("👉 ป้อนความหน่วงระหว่างการพิมพ์แต่ละหลัก (วินาที, เช่น 0.05): ").strip())
            if character_delay >= 0:
                break
            else:
                print("❌ ความหน่วงต้องเป็นค่าบวก")
        except ValueError:
            print("❌ กรุณาป้อนเป็นตัวเลขเท่านั้น")

    # จัดเรียง PIN เพื่อให้เริ่มจากน้อยไปมาก
    if start_pin > end_pin:
        print("🔄 PIN เริ่มต้นมากกว่า PIN สิ้นสุด! จะทำการสลับช่วงเพื่อรันจากน้อยไปมาก...")
        return end_pin, start_pin, loop_delay, character_delay
    else:
        return start_pin, end_pin, loop_delay, character_delay

def run_pin_typer():
    """ฟังก์ชันหลักในการควบคุมการพิมพ์"""
    start_pin, end_pin, loop_delay, character_delay = get_user_config()
    
    print("\n" + "=" * 50)
    print("🖱️ **ขั้นตอนที่ 1: คลิกตำแหน่งที่ต้องการพิมพ์**")
    print("กรุณาคลิกเมาส์ซ้ายหนึ่งครั้งในช่องป้อนข้อความที่คุณต้องการให้โปรแกรมพิมพ์")
    print("=" * 50)

    # เริ่มจับการคลิกเมาส์
    with MouseListener(on_click=on_click) as listener:
        listener.join()
    
    if mouse_position is None:
        print("❌ ไม่มีการคลิกเมาส์ โปรแกรมยกเลิกการทำงาน")
        sys.exit()

    print("\n" + "=" * 50)
    print(f"🕒 **ขั้นตอนที่ 2: นับถอยหลัง 5 วินาที**")
    print("กรุณาเตรียมตัวให้พร้อม...")
    
    for i in range(5, 0, -1):
        print(f"   เริ่มใน {i} วินาที...")
        time.sleep(1)
        
    print("\n" + "🚀 **เริ่มต้นการพิมพ์...**")
    print(f"ช่วง PIN: {start_pin:04d} ถึง {end_pin:04d}")
    print(f"Loop Delay (ระหว่าง PIN): {loop_delay}s | Char Delay (ระหว่างหลัก): {character_delay}s")
    print("-" * 50)
    
    # เริ่มการวนลูปพิมพ์ PIN
    for pin_attempt in range(start_pin, end_pin + 1):
        current_pin = f"{pin_attempt:04d}"
        
        # 1. พิมพ์ PIN ทีละหลัก พร้อมดีเลย์ระหว่างหลัก
        for char in current_pin:
            keyboard.type(char)
            time.sleep(character_delay) # ดีเลย์ระหว่างหลัก

        # 2. พิมพ์ Backspace เพื่อลบ PIN ที่พิมพ์ไป (4 ตัวอักษร) เพื่อเตรียมพิมพ์ PIN ถัดไป
        for _ in range(len(current_pin)):
            keyboard.press('\b') 
            keyboard.release('\b')
        
        print(f"พิมพ์: {current_pin} | สถานะ: พิมพ์และลบแล้ว")
        
        # 3. ดีเลย์ระหว่าง PIN แต่ละตัว
        time.sleep(loop_delay)

    print("\n" + "=" * 50)
    print("✅ **เสร็จสิ้นการทำงาน**")
    print(f"พิมพ์ PIN ครบทุกตัวตั้งแต่ {start_pin:04d} ถึง {end_pin:04d} แล้ว")
    print("=" * 50)

if __name__ == "__main__":
    try:
        run_pin_typer()
    except Exception as e:
        print(f"\n❌ เกิดข้อผิดพลาดในโปรแกรม: {e}")