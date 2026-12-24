from pathlib import Path
import tempfile
import shutil

temp_path = tempfile.gettempdir() # ดึงที่อยู่ path ของ Temp ภายในระบบ เหมือน %temp%

folder = Path(temp_path)



for p in folder.iterdir(): # วนลูปดูใน path ของ temp ทั้งหมด

    print(p.name, p.is_dir(),p.is_file(),p)

    try:
        if p.is_dir() : # เช็คว่าเป็นโฟลเดอร์หรือไม่
            shutil.rmtree(p)

        if p.is_file(): # เช็คว่าเป็นไฟล์ปกติหรือไม่
            p.unlink()
            
    except Exception as e :
        print("Can't Delete : ",e) # ถ้าไม่สามารถลบได้จะแจ้งว่าเพราะอะไร และข้าม
        pass

