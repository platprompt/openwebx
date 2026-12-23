# ชุดส่งมอบ OpenWebX

ส่ง delivery.zip ให้ AI แล้วบอกให้อ่าน CMS-INTEGRATION.md ระบุปลายทางตอนสร้างด้วย --cms elementor หรือ --cms shopify และเพิ่ม --native ถ้าต้องการแก้ไขเป็นรายช่อง ตัวเลือกนี้กำหนดงานให้ AI รับช่วงตัดเทมเพลต หากยังไม่เลือก CMS ให้แจ้งชื่อในแชตได้เลย

## แบบ A ส่วน HTML ที่สมบูรณ์ในตัวเอง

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

## แบบ B เว็บไซต์เต็ม หลายหน้าและหลายไฟล์

ใช้เฉพาะโฟลเดอร์เว็บสาธารณะที่ตรวจทุกไฟล์แล้ว คำสั่งนี้สร้างไฟล์ในเครื่อง ไม่อัปโหลดเว็บไซต์

~~~bash
python -X utf8 plugins/openwebx/skills/web-studio/scripts/export.py docs/demos/lowlight dist/magazine --title "Lowlight" --lang en --site-url https://platprompt.github.io/openwebx/demos/lowlight/
~~~

1. เปลี่ยนโฟลเดอร์ต้นทาง ชื่อ ภาษา และ URL ปลายทางเป็นของคุณ ตรวจ canonical รูป ลิงก์ เครดิต และสิทธิ์ใช้งาน สร้างโฟลเดอร์ปลายทางใหม่เสมอ
2. แตก delivery.zip แล้วอัปโหลดสิ่งที่อยู่ข้างใน site/ ไปยัง URL ที่ระบุ รักษาเส้นทางย่อย เปิด URL จาก embed/site-url.txt ให้ได้ก่อนติดตั้ง
3. ใช้ไฟล์ปลายทางเหมือนตารางข้างบน แต่แบบ B จะแสดงเว็บที่โฮสต์แล้วผ่าน iframe พร้อมลิงก์เปิดเต็มหน้า ถ้าใช้ URL ตัวอย่างจะยังเห็นเว็บตัวอย่างของ PlatPrompt
4. Divi ใช้ Code module, Squarespace ใช้ Code block, Framer ใช้ Embed, Ghost ใช้ HTML card, Adobe Commerce ใช้ Page Builder HTML Code และ Drupal ใช้บล็อกที่อนุญาตให้ใส่ HTML ให้วาง embed/fragment.html ในจุดที่ระบบอนุญาต Joomla ใช้ Iframe Wrapper กับ URL โดยตรง ตรวจการรองรับตามรุ่น แพ็กเกจ และสิทธิ์ของผู้ใช้
5. กรณี WooCommerce ให้สร้างสินค้าและเชื่อมบล็อกตะกร้าและชำระเงินของร้านจริงบนเว็บทดสอบก่อน หากต้องการแก้ไขทีละองค์ประกอบใน CMS ให้สร้างเทมเพลต ฟิลด์ และรายการเนื้อหาของระบบนั้นจากซอร์สที่แนบ
6. หน้า SEO ต้องมีเนื้อหา HTML บน URL จริงของเว็บ ตรวจชื่อหน้า คำอธิบาย ลิงก์ sitemap และการเปิดโดยไม่ล็อกอิน แยกหน้าในบัญชีและสถานะสั่งซื้อออกจากดัชนี หากเว็บห้ามฝังให้ใช้ลิงก์ตรงหรือสร้างหน้าด้วย CMS ห้ามปิดการป้องกันเพื่อบังคับให้แสดงผล

อ่าน CMS.md ในไฟล์ ZIP สำหรับขั้นตอนรายระบบและลิงก์คู่มือ ทดสอบบนสำเนาเว็บไซต์ก่อนทุกครั้ง การทดสอบไฟล์ในเครื่องไม่ได้ยืนยันว่าติดตั้งจริงสำเร็จ

## แบบ C ตัดเป็นหน้าที่แก้เนื้อหาใน CMS ได้

1. ใช้คำสั่งแบบ B แล้วเปิด `cms/pages.json` คู่กับ `site/` ทำสำเนารายการไว้สำหรับกรอกชื่อเทมเพลตใน `destinationTemplate` แต่ละแถวแทนไฟล์ HTML หนึ่งไฟล์ เพิ่มหน้าที่ JavaScript สร้างเองและสถานะต่าง ๆ ลงในแผนด้วย ห้ามอัปโหลด JSON นี้เป็นธีม
2. ตัวอย่างร้านดอกไม้ แยกส่วนหัวและท้ายเว็บเป็นส่วนกลาง หน้ารวมดอกไม้ใช้รายการสินค้า หน้ารายละเอียดใช้เทมเพลตเดียวซ้ำกับสินค้าหลายชิ้น นำหัวข้อ รูปและคำบรรยายไปใส่ช่องของระบบ เปลี่ยนลิงก์เป็นเส้นทางใหม่ ผูกตัวเลือก ราคา และสต็อกกับแค็ตตาล็อกจริง
3. ใน Elementor ให้สร้าง Heading, Image และ Button แยกเมื่อต้องการแก้ทีละชิ้น ใน Avada ใช้ Container, Column และ Elements ใน Shopify แยก section และกำหนด settings สำหรับข้อมูลที่แก้ได้ เลือกใช้ตะกร้าและ checkout ของแพลตฟอร์ม
4. เทียบ title, H1, description, canonical และ robots ทุกหน้ากับ URL จริง ทดสอบฟอร์ม การชำระเงินในโหมดทดสอบ หน้าขอบคุณ และกรณีผิดพลาดก่อนเปิดใช้ บันทึกเทมเพลตเดิมเพื่อย้อนกลับได้
