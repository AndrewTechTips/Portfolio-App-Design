<div align="center">

  <h1>🌐 Developer Portfolio</h1>

  <p>
    A personal portfolio website built with <strong>Python</strong> and <strong>Streamlit</strong>.<br />
    Projects are loaded dynamically from a CSV file, and visitors can send messages directly via a working contact form.
  </p>

  <p>
    <img src="https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python" />
    <img src="https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white" alt="Streamlit" />
    <img src="https://img.shields.io/badge/pandas-150458?style=for-the-badge&logo=pandas&logoColor=white" alt="pandas" />
    <img src="https://img.shields.io/badge/SMTP-Gmail-D14836?style=for-the-badge&logo=gmail&logoColor=white" alt="Gmail SMTP" />
  </p>

  <h3>
    <a href="https://andrew-portfolio.streamlit.app/">🔗 OPEN PORTFOLIO</a>
  </h3>

</div>

<br />

---

## ✨ Features

* **📋 CSV-Driven Projects:** All project cards (title, description, image, GitHub link) are read from `data.csv` — add a new row to publish a new project, no code changes needed.
* **🖼️ Two-Column Layout:** Projects are split automatically into two equal columns using pandas and Streamlit's grid system.
* **📬 Working Contact Form:** Visitors can send messages directly from the site — emails arrive via Gmail SMTP with SSL, password stored securely as an environment variable.
* **🗂️ Multi-Page App:** Follows Streamlit's native `pages/` convention for clean multi-page routing.

---

## 🧠 Under the Hood

### Dynamic Project Cards
Projects are loaded with pandas and split into two columns automatically — adding a new project is as simple as adding a row to `data.csv`:

```python
df = pandas.read_csv("data.csv", sep=";")
middle = len(df) // 2

with col3:
    for index, row in df[:middle].iterrows():
        st.header(row["title"])
        st.write(row["description"])
        st.image("assets/" + row["image"])
        st.write(f"[Source Code]({row['url']})")
```

### Contact Form with Gmail SMTP
Messages submitted through the contact form are sent as real emails using Python's built-in `smtplib` over SSL — no third-party email service needed:

```python
def send_email(message):
    password = os.getenv("PASSWORD")  # never hardcoded
    context = ssl.create_default_context()
    with smtplib.SMTP_SSL("smtp.gmail.com", 465, context=context) as server:
        server.login(username, password)
        server.sendmail(username, receiver, message)
```

---

## 📁 Project Structure

```
Portfolio/
├── pages/
│   └── Contact_Us.py     # Contact form page (Streamlit multi-page convention)
├── assets/               # Project screenshots & profile photo
├── Home.py               # Main page — bio & project cards
├── send_email.py         # Gmail SMTP email utility
├── data.csv              # Project data — title, description, image, url
├── requirements.txt      # Python dependencies
└── README.md
```

---

## 🚀 Getting Started

1. **Clone the repository:**
    ```bash
    git clone https://github.com/AndrewTechTips/Portfolio.git
    cd Portfolio
    ```

2. **Install dependencies:**
    ```bash
    pip install -r requirements.txt
    ```

3. **Set your Gmail password as an environment variable:**
    ```bash
    export PASSWORD="your_gmail_app_password"
    ```
    > ⚠️ Use a [Gmail App Password](https://myaccount.google.com/apppasswords), not your real account password.

4. **Run the app:**
    ```bash
    streamlit run Home.py
    ```

---

## 📬 Contact

* **LinkedIn:** [Andrei Condrea](https://www.linkedin.com/in/andrei-condrea-b32148346)
* **Email:** condrea.andrey777@gmail.com

<p align="center">
  <i>"A portfolio is never finished — only paused." 🚀</i>
</p>