# ===============================================
# A. قسم الاستيراد (Imports Section)
# الهدف: استدعاء المكتبات اللازمة للمشروع
# ===============================================

# مكتبة OS (Operating System) - للتعامل مع مسارات الملفات والمجلدات
import os 
# مكتبة Pandas - لقراءة ومعالجة البيانات الجدولية (CSV/Excel)
import pandas as pd


# ===============================================
# B. قسم الإعدادات (Configuration)
# ===============================================

# 1. اسم المجلد الذي يحتوي على ملفات البيانات (source_data)
FOLDER_NAME = 'source_data' 

# 2. بناء المسار الكامل للمجلد (لضمان العثور عليه بغض النظر عن موقع السكريبت)
# هذا السطر يضمن أن بايثون يبحث في المجلد source_data الذي يقع بجوار ملف excel_merger.py
DATA_FOLDER = os.path.join(os.path.dirname(os.path.abspath(__file__)), FOLDER_NAME)

# 3. القائمة الجامعة (List): سنستخدمها لتخزين كل جداول البيانات المقروءة مؤقتاً
all_data_frames = [] 

print(f"بدء عملية البحث في المجلد: {DATA_FOLDER}...")


# ===============================================
# C. قسم المعالجة والقراءة (Processing and Reading)
# ===============================================

# التكرار عبر كل الملفات والمجلدات الموجودة داخل 'source_data'
# os.listdir(DATA_FOLDER) تعطينا قائمة بأسماء الملفات داخل المجلد
for filename in os.listdir(DATA_FOLDER):
    
    # 1. الشرط: نتأكد أن الملف هو إما CSV أو XLSX
    if filename.endswith(('.csv', '.xlsx')):
        
        # 2. بناء المسار الكامل للملف (مثال: source_data\Sales_Q1_2024.csv)
        file_path = os.path.join(DATA_FOLDER, filename)
        
        # 3. قراءة الملف باستخدام معالجة الأخطاء (try/except)
        try:
            # إذا كان ملف CSV نستخدم read_csv()
            current_df = pd.read_csv(file_path)
            
            # 4. إضافة قيمة مضافة: نضيف عموداً لتتبع مصدر البيانات
            current_df['Source_File'] = filename
            
            # 5. التخزين المؤقت: إضافة الجدول المقروء للقائمة الجامعة
            all_data_frames.append(current_df)
            
            print(f"  > تم قراءة الملف بنجاح: {filename}")
            
        except Exception as e:
            print(f"❌ خطأ في قراءة ملف {filename}. تم تخطي الملف: {e}")


# ===============================================
# D. قسم الدمج والحفظ (Concatenation and Saving)
# ===============================================

# 1. الشرط: للتأكد من أن القائمة ليست فارغة
if all_data_frames:
    
    # 2. الدمج الفعلي (Concatenation)
    # pd.concat(): يجمع كل جداول البيانات فوق بعضها البعض
    combined_df = pd.concat(all_data_frames, ignore_index=True)
    
    print("\n✅ تم دمج جميع الملفات بنجاح!")
    print(f"إجمالي عدد الصفوف (Rows) المدمجة: {len(combined_df)}")
    
    # 3. تحديد اسم الملف النهائي والحفظ في ملف إكسل
    OUTPUT_FILE_NAME = 'Quarterly_Sales_Report_Combined.xlsx'
    
    try:
        # to_excel(): يحفظ جدول البيانات المدمج في ملف Excel جديد
        # index=False: لمنع ظهور أرقام الصفوف الداخلية في الإكسل
        combined_df.to_excel(OUTPUT_FILE_NAME, index=False)
        
        print("\n------------------------------------")
        print(f"⭐ اكتملت الأتمتة بنجاح! تم حفظ التقرير الموحد.")
        print(f"اسم الملف النهائي: {OUTPUT_FILE_NAME}")
        print("------------------------------------")

    except Exception as e:
        print(f"❌ فشل حفظ الملف: {e}")
        
# إذا لم يتم العثور على أي بيانات، نطبع رسالة إخطار
else:
    print("\n❌ لم يتم العثور على أي ملفات للدمج. تأكدي من ترتيب الملفات صحيحاً.")