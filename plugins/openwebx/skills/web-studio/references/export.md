# ชุดส่งมอบ OpenWebX

เปิด `index.html` ในเบราว์เซอร์ได้โดยตรง เก็บ `delivery.zip` สำหรับส่งต่อทั้งชุด เลือกวิธีเดียวต่อหน้า ทดลองกับสำเนาเว็บก่อน ทุกแบบใช้ HTML ชุดเดียวกัน เนื้อหาภายในเป็นส่วนออกแบบคงที่ หากต้องแก้ข้อมูลด้วยช่องของ CMS ให้สร้างฟิลด์และผูกข้อมูลเพิ่ม

| ปลายทาง | ไฟล์และวิธีใช้ |
| --- | --- |
| [WordPress Theme](https://developer.wordpress.org/themes/classic-themes/basics/template-files/) | ติดตั้งเฉพาะ `wordpress/openwebx-page.zip` ในเว็บทดสอบใหม่ เป็นธีมคลาสสิกที่ใช้หน้าออกแบบเป็นหน้าแรกและแสดงเนื้อหาเดิมผ่าน index ในหน้าอื่น การเปิดธีมมีผลทั้งเว็บ |
| [WordPress Page](https://developer.wordpress.org/themes/classic-themes/templates/page-template-files/) | ใส่ `wordpress/page-openwebx.php` ใน child theme แบบคลาสสิก แล้วเลือกเทมเพลต OpenWebX ในหน้าที่ต้องการ หน้าแสดงงานคงที่แทนเนื้อหาเดิม อีกทางคือวาง `wordpress/custom-html.txt` ในโหมดแก้โค้ดของ Gutenberg |
| [Elementor](https://elementor.com/help/html-widget/) | ทดลองนำเข้า `elementor/page.json` เป็นเทมเพลตที่มี HTML widget เดียว หรือวาง `elementor/html-widget.html` ใน HTML widget |
| [Avada / Fusion](https://avada.com/documentation/code-block-element/) | วาง `avada/fusion-code-block.html` ใน Code Block แล้วตรวจในหน้าจริง เป็นโค้ดสำหรับบล็อกเดียว |
| [Shopify](https://shopify.dev/docs/storefronts/themes/architecture/sections) | เพิ่ม `shopify/sections/openwebx.liquid` ที่ sections ของสำเนาธีม แล้ว Add section → OpenWebX ต้องผูกสินค้า ตะกร้าและข้อมูลร้านแยกเมื่อมีการซื้อขาย |
| [Webflow](https://help.webflow.com/hc/en-us/articles/33961332238611-Custom-code-embed) | ใช้ `webflow/code-embed.html` ใน Code Embed ถ้าเจอ SPLIT-REQUIRED ให้แยกส่วนก่อน |
| CMS อื่น | ใช้ `embed/fragment.html` ในช่องที่อนุญาต HTML, CSS และ JavaScript หรือใช้ `index.html` ในกรอบแยกเมื่อระบบรองรับ เช่น [Wix](https://support.wix.com/en/article/studio-editor-adding-an-html-iframe-element) ปรับความสูงและทดสอบในมือถือ |

สิทธิ์ผู้แก้ไขและนโยบายเว็บไซต์อาจกรองสคริปต์หรือ CSS ถ้าโดนตัดให้ใช้วิธีที่แพลตฟอร์มอนุญาต อย่าปิดระบบป้องกัน ตรวจปุ่มหลัก การโหลดซ้ำ การแสดงผลจอแคบ และผลกระทบต่อส่วนอื่นของธีม แยกผลทดสอบแต่ละปลายทางให้ชัด

## สำหรับผู้สร้าง

ในโฟลเดอร์ Skill ใช้ `python scripts/export.py SOURCE NEW_FOLDER --title "ชื่อหน้า" --lang th` เตรียม SOURCE ด้วย `body.html` เฉพาะส่วนเนื้อหาและ `style.css` โดยให้ทุกกฎอยู่ใต้ `.owx-page` ซึ่งระบบสร้างให้ ใช้ `script.js` เมื่อจำเป็นเท่านั้น ใช้ฟังก์ชันปิดและหา root จาก `document.currentScript.previousElementSibling` ตอนเริ่ม หลีกเลี่ยง global, id ซ้ำและการพึ่ง CDN ใช้ SVG ในหน้า รักษาเส้นทางลิงก์และสิทธิ์ภาพ ตรวจโค้ดต้นทางเองเสมอ เครื่องมือไม่ได้กรองโค้ดอันตราย

ใช้กับส่วนหน้าแบบพกพาที่ทบทวนแล้วเท่านั้น สำหรับแอปที่ต้องมีเซิร์ฟเวอร์ให้ส่งโปรเจกต์เต็มพร้อมขั้นตอนรันและขอบเขตข้อมูลแยก ส่งออกเฉพาะส่วนที่ทำงานเองได้ ทดสอบแบบออฟไลน์ก่อนรับรอง ห้ามนำความลับ ลิงก์ภายใน หรือข้อมูลลูกค้าใส่ชุดส่งมอบ
