<div dir="rtl">

# آيديات ملصقات تليجرام المميزة

[English](README.md)

دور على الملصق المميز بشكله، وانسخ الآيدي لبوتك. 4,199 ملصق من 37 حزمة، وكل واحد إله صورة ووصف وكلمات بحث عربية. مجاني وبلا توكن.

**[افتح المعرض](https://omarjihad.github.io/telegram-premium-emoji/)** · [آيديات جاهزة لأزرار البوت](https://omarjihad.github.io/telegram-premium-emoji/roles.html)

## شلون تستخدم الآيدي

بالرسالة، بوضع HTML:

</div>

```html
<tg-emoji emoji-id="5456140674028019486">⚡️</tg-emoji>
```

<div dir="rtl">

على الزر:

</div>

```json
{"text": "افتح", "callback_data": "open", "icon_custom_emoji_id": "5456140674028019486"}
```

<div dir="rtl">

المعرض يكتبلك الكود: اضغط «تحديد»، علّم الملصقات الي تريدها، وافتح [أزراري](https://omarjihad.github.io/telegram-premium-emoji/#my). تكتب اسم كل زر وتختار لونه، تشوف شكله مثل تليجرام، وتنسخ الكود للمكتبة الي تستخدمها.

بوتات كاملة جاهزة للنسخ بمجلد [examples](examples).

## وين يشتغل

- **الخاص والكروبات:** لازم صاحب البوت عنده تليجرام بريميوم.
- **القنوات وغيرها:** لازم البوت عنده يوزر إضافي مشترى من Fragment.

إذا ما متوفر الشرط، تليجرام يعرض الإيموجي العادي بداله.

## ويا الذكاء الاصطناعي

دز هذا السطر ويا طلبك:

</div>

```
Read https://omarjihad.github.io/telegram-premium-emoji/llms.txt and choose Telegram premium emoji from it for my bot. Use only the IDs listed there.
```

<div dir="rtl">

حتى Claude و Codex و Cursor يبحثون وحدهم، اربط هذا الـ MCP مرة وحدة:

</div>

```
claude mcp add --transport http telegram-emoji https://telegram-emoji.omerjihad230.workers.dev/mcp
```

<div dir="rtl">

## بحث بالعربي من الكود

</div>

```
https://telegram-emoji.omerjihad230.workers.dev/search?q=تاج+ذهبي
```

```python
# pip install git+https://github.com/omarjihad/telegram-premium-emoji
from telegram_premium_emoji import search
print(search("تاج ذهبي")[0].id)
```

<div dir="rtl">

## ضيف حزمتك

إذا عندك حزمة وتريدها تطلع بالموقع، افتح [طلب جديد](https://github.com/omarjihad/telegram-premium-emoji/issues/new/choose) واكتب رابطها. وإذا الحزمة إلك وتريد تشيلها، نفس الشي.

الرسومات ملك أصحاب الحزم. المشروع يخزن الآيديات والأوصاف والروابط بس، والصور تتحمل من تليجرام.

</div>
