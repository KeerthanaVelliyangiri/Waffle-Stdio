🍩 𝗪𝗮𝗳𝗳𝗹𝗲 𝗦𝘁𝗱𝗶𝗼 – 𝗢𝗻𝗹𝗶𝗻𝗲 𝗪𝗮𝗳𝗳𝗹𝗲 𝗢𝗿𝗱𝗲𝗿𝗶𝗻𝗴 𝗪𝗲𝗯 𝗔𝗽𝗽

Waffle Stdio is a full-stack web application that allows customers to browse waffle products, view product details, and place online orders. It simplifies the ordering process for a waffle shop by integrating a user-friendly frontend, backend order handling, and a connected MySQL database.

🖥️ 𝗙𝗲𝗮𝘁𝘂𝗿𝗲𝘀

📋 𝗣𝗿𝗼𝗱𝘂𝗰𝘁 𝗖𝗮𝘁𝗮𝗹𝗼𝗴 – View waffle items with images, descriptions, and prices

🧁 𝗣𝗿𝗼𝗱𝘂𝗰𝘁 𝗗𝗲𝘁𝗮𝗶𝗹 𝗣𝗮𝗴𝗲 – Each product has its own detail page and “Buy Now” button

📝 𝗖𝗵𝗲𝗰𝗸𝗼𝘂𝘁 𝗙𝗼𝗿𝗺 – Customers can enter name, phone, email, address, quantity, and toppings

💾 𝗗𝗮𝘁𝗮𝗯𝗮𝘀𝗲 𝗜𝗻𝘁𝗲𝗴𝗿𝗮𝘁𝗶𝗼𝗻 – Orders are stored in a MySQL database via Python CGI scripts

📧 𝗢𝗿𝗱𝗲𝗿 𝗖𝗼𝗻𝗳𝗶𝗿𝗺𝗮𝘁𝗶𝗼𝗻 𝗣𝗮𝗴𝗲 – Shows user details after successful order submission

🎨 𝗖𝘂𝘀𝘁𝗼𝗺 𝗗𝗲𝘀𝗶𝗴𝗻 – Styled with HTML and CSS for a clean and responsive layout

🛠️ 𝗧𝗲𝗰𝗵 𝗦𝘁𝗮𝗰𝗸

𝗙𝗿𝗼𝗻𝘁𝗲𝗻𝗱: HTML, CSS

𝗕𝗮𝗰𝗸𝗲𝗻𝗱: Python (CGI)

𝗗𝗮𝘁𝗮𝗯𝗮𝘀𝗲: MySQL (via XAMPP phpMyAdmin)

𝗪𝗲𝗯 𝗦𝗲𝗿𝘃𝗲𝗿: Apache (XAMPP)

📂 𝗙𝗼𝗹𝗱𝗲𝗿 𝗦𝘁𝗿𝘂𝗰𝘁𝘂𝗿𝗲 (𝗕𝗮𝘀𝗶𝗰)

/waffle-stdio

│── index.html

│── product.html

│── icewaf1.html

│── iw1checkout.html

│── contact.html

│── orders.py

│── /images

│    └── icewaf1.jpg

🚀 𝗛𝗼𝘄 𝗜𝘁 𝗪𝗼𝗿𝗸𝘀

User opens 𝗽𝗿𝗼𝗱𝘂𝗰𝘁 𝗽𝗮𝗴𝗲 → clicks a product

Redirects to 𝗽𝗿𝗼𝗱𝘂𝗰𝘁 𝗱𝗲𝘁𝗮𝗶𝗹 𝗽𝗮𝗴𝗲 → clicks 𝗕𝘂𝘆 𝗡𝗼𝘄

Fills the 𝗰𝗵𝗲𝗰𝗸𝗼𝘂𝘁 𝗳𝗼𝗿𝗺 → submits

𝗼𝗿𝗱𝗲𝗿𝘀.𝗽𝘆 script stores data in MySQL database

Shows 𝗢𝗿𝗱𝗲𝗿 𝗦𝘂𝗰𝗰𝗲𝘀𝘀𝗳𝘂𝗹𝗹𝘆 confirmation to the user
