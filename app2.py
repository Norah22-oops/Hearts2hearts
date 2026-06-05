
import streamlit as st

st.markdown("""
<style>
p {
    font-size: 24px !important;
}
</style>
""", unsafe_allow_html=True)

st.title("About Hearts2Hearts")

st.set_page_config(page_title="Hearts2Hearts", page_icon="💙2️⃣💙", layout="wide")

with st.container():
     st.subheader("Hi, I'm a S2U and this is a website dedicated for H2H.")
     st.write("Let's get started!")

st.sidebar.title("H2H")
st.sidebar.write("Overview of H2H")
st.sidebar.write("Songs")
st.sidebar.write("Members")


with st.container():
     st.subheader("Overview of H2H")
     st.image("https://i.pinimg.com/736x/87/7b/c9/877bc919a739799f3dc7df2a4d164abd.jpg")

     st.write("""Hearts2Hearts is an eight-member K-pop girl group under SM Entertainment. They debuted on
               February 24, 2025, with their single album called The Chase.
               The group has eight members: Carmen, Jiwoo,
                Yuha, Stella, Juun, A-na, Ian, and Ye-on.""")
     st.write("""Their fandom name is S2U.The name reflects a heart-to-heart connection with fans, 
                 and their official color is sky blue. They have a mascot character called Falabella,
                 and the group’s name symbolizes connecting globally through music and emotion.""")

     st.subheader("Hearts2Hearts' Logo!!")
     st.image("https://i.pinimg.com/736x/ac/28/65/ac2865c98c36e67d23b429e63a4469c8.jpg")

     st.write("Follow them on")
     st.write("[YouTube >] (https://youtube.com/c/hearts2hearts.official)")
     st.write("[TikTok >] (https://tiktok.com/@hearts2hearts)")
     st.write("[Instagram >] (https://instagram.com/hearts2hearts)")
     st.write("[Facebook >] (https://facebook.com/hearts2hearts)")
     st.write("[Twitter/X >] (https://twitter.com/hearts2hearts)")
     st.write("[Weverse >] (https://weverse.net/hearts2hearts)")
     st.write("[Bilibili >] (https://bilibili.com/hearts2hearts)")
     st.write("[Weibo >] (https://weibo.com/hearts2hearts)")
     st.write("[Douyin >] (https://douyin.com/hearts2hearts)")

with st.container():
     st.subheader("Songs")

     st.write("Hearts2Hearts have released, as of May 2026: "
              "1 mini album, 1 single album, 4 digital singles, and 2 remix albums.")




     st.markdown(
          "<h1 style='color: blue; font-size: 34px;'>The Chase 1st Single</h1>",
          unsafe_allow_html=True)

     st.write(" -The Chase")
     st.write(" -Butterflies")


     left, right = st.columns([2, 1])

     with left:
          st.image("https://i.pinimg.com/736x/a0/92/52/a09252a3c4d015d919b7a282ed6e7ea5.jpg", width=830)

     with right:
          st.image("https://i.pinimg.com/736x/ba/15/1c/ba151c4c6533f4df442510ae7c7ce7e9.jpg")
          st.image("https://i.pinimg.com/736x/64/be/c1/64bec16d27014223c90d93b92989a356.jpg")
          st.image("https://i.pinimg.com/736x/73/68/36/73683697b416a8a5667cfb725c94b491.jpg")




     st.markdown(
          "<h1 style='color: pink; font-size: 34px;'>Style 2nd Single</h1>",
          unsafe_allow_html=True)

     st.write(" -Style")


     left, right = st.columns([2, 1])

     with left:
          st.image("https://i.pinimg.com/736x/71/89/11/71891177e254f8eab81e7d197908545f.jpg", width=830)

     with right:
          st.image("https://i.pinimg.com/736x/6b/85/72/6b8572d7d7bb18deefe938127855524f.jpg")
          st.image("https://i.pinimg.com/736x/f5/25/96/f5259685dee36e867e394f3a03a56ac7.jpg")
          st.image("https://i.pinimg.com/736x/5c/bf/4a/5cbf4af4b98d23dc16b62fe8fe9a5a7d.jpg")



     st.markdown(
          "<h1 style='color: green; font-size: 34px;'>Pretty Please Pre-Release Single</h1>",
          unsafe_allow_html=True)

     st.write(" -Pretty Please")


     left, right = st.columns([2, 1])

     with left:
          st.image("https://i.pinimg.com/736x/d1/c0/68/d1c068f2890913b6a7c15f7688abc13d.jpg", width=830)

     with right:
          st.image("https://i.pinimg.com/736x/13/bf/7d/13bf7de12279cf7f331247fc37aff68b.jpg")
          st.image("https://i.pinimg.com/736x/f9/ab/fc/f9abfc62c3c24e7b69dce30f02ebad4f.jpg")
          st.image("https://i.pinimg.com/736x/5c/c1/58/5cc1582045087c103f9e8c2af3f6875b.jpg")



     st.markdown(
          "<h1 style='color: red; font-size: 34px;'>Focus 1st Mini Album</h1>",
          unsafe_allow_html=True)

     st.write(" -Focus")
     st.write("Apple Pie")
     st.write("Flutter")
     st.write("Blue Moon")

     left, right = st.columns([2, 1])

     with left:
          st.image("https://i.pinimg.com/736x/ce/0f/23/ce0f23b61daaaf08be6550d6bb4609b0.jpg", width=830)

     with right:
          st.image("https://i.pinimg.com/736x/b3/c4/db/b3c4db3377984eef0d303dc75981ab4d.jpg")
          st.image("https://i.pinimg.com/736x/0b/9d/92/0b9d92b70619c5e0e1e07d1319c66084.jpg")
          st.image("https://i.pinimg.com/736x/2b/5a/f9/2b5af904b5ff793f60c703f42410c828.jpg")




     st.markdown(
          "<h1 style='color: yellow; font-size: 34px;'>Rude Digital Single</h1>",
          unsafe_allow_html=True)

     st.write(" -Rude")

     left, right = st.columns([2, 1])

     with left:
          st.image("https://i.pinimg.com/1200x/7b/30/a4/7b30a430801f32ce22d12592514cb199.jpg", width=860)

     with right:
          st.image("https://i.pinimg.com/736x/c7/27/72/c72772d2c2895d1d002c0980bbf86912.jpg")
          st.image("https://i.pinimg.com/736x/79/8f/13/798f1324941a7fe91870355c4cd2b0b5.jpg")
          st.image("https://i.pinimg.com/736x/d2/d5/97/d2d597183266f817462bd3fb145043d6.jpg")




     with st.container():
          st.subheader("Members")


     st.markdown(
          "<h1 style='color: blue; font-size: 34px;'>Jiwoo</h1>",
          unsafe_allow_html=True)

     st.image("https://i.pinimg.com/736x/9f/c1/4d/9fc14dde47dfc2915e59e9f37afa5821.jpg")

     st.write("Stage Name - Jiwoo")
     st.write("Birth Name - Choi Jiwoo")
     st.write("Date of Birth - 7,September,2006")
     st.write("Birthplace -  Godeok-dong, Gangdong-gu, Seoul, South Korea")
     st.write("Position(s) - Leader, Dancer, Rapper, Vocalist, Visual")
     st.write("Height - 169 cm (5'7)")
     st.write("MBTI - ISTJ")
     st.write("Blood Type - A")
     st.write("Nationality - Korean")
     st.write("Zodiac Sign - Virgo")



     st.markdown(
          "<h1 style='color: yellow; font-size: 34px;'>Carmen</h1>",
          unsafe_allow_html=True)

     st.image("https://i.pinimg.com/736x/c4/e7/77/c4e777b4149228897202eb6f1e23c840.jpg")

     st.write("Stage Name - Carmen")
     st.write("Birth Name - Nyoman Ayu Carmenita")
     st.write("Date of Birth - 28,March,2006")
     st.write("Birthplace -   Denpasar, Bali, Indonesia")
     st.write("Position(s) - Main Vocal")
     st.write("Height - 168 cm (5'6)")
     st.write("MBTI - INFP")
     st.write("Blood Type - O")
     st.write("Nationality - Indonesian")
     st.write("Zodiac Sign - Aries")

     st.markdown(
          "<h1 style='color: cyan; font-size: 34px;'>Yuha</h1>",
          unsafe_allow_html=True)

     st.image("https://i.pinimg.com/736x/de/f0/25/def0254af32dd739ddd4685fb8ea0f7b.jpg")

     st.write("Stage Name - Yuha")
     st.write("Birth Name - Yu Haram")
     st.write("Date of Birth - 12,April,2007")
     st.write("Birthplace -  Bangokgwanseol-dong, Wonju, Gangwon-do, South Korea")
     st.write("Position(s) - Vocalist, Dancer")
     st.write("Height - 164 cm (5'5)")
     st.write("MBTI - INTJ")
     st.write("Blood Type - B")
     st.write("Nationality - Korean")
     st.write("Zodiac Sign - Aries")



     st.markdown(
          "<h1 style='color: pink; font-size: 34px;'>Stella</h1>",
          unsafe_allow_html=True)

     st.image("https://i.pinimg.com/736x/cd/19/d7/cd19d7bb5498a8d4acb32df309e5cfb5.jpg")

     st.write("Stage Name - Stella")
     st.write("Birth Name - Kim Dahyun")
     st.write("Date of Birth - 18,June,2007")
     st.write("Birthplace -  Ulsan, South Korea")
     st.write("Position(s) - Vocalist")
     st.write("Height - 167 cm (5'6)")
     st.write("MBTI - ENFP")
     st.write("Blood Type - O")
     st.write("Nationality - Korean-Canadian")
     st.write("Zodiac Sign - Gemini")



     st.markdown(
          "<h1 style='color: red; font-size: 34px;'>Juun</h1>",
          unsafe_allow_html=True)

     st.image("https://i.pinimg.com/736x/08/53/2f/08532f47804a76d58ad33b272671d26e.jpg")

     st.write("Stage Name - Juun")
     st.write("Birth Name - Kim Jueun")
     st.write("Date of Birth - 3,December,2008")
     st.write("Birthplace -  Goyang, Gyeonggi-do, South Korea")
     st.write("Position(s) - Main Dancer, Rapper, Vocalist")
     st.write("Height - 166 cm (5'5)")
     st.write("MBTI - ISFJ")
     st.write("Blood Type - A")
     st.write("Nationality - Korean")
     st.write("Zodiac Sign - Sagittarius")



     st.markdown(
          "<h1 style='color: purple; font-size: 34px;'>A-na</h1>",
          unsafe_allow_html=True)

     st.image("https://i.pinimg.com/736x/1e/d3/3b/1ed33b3734628090ceb8bbb7bd7ba89c.jpg")

     st.write("Stage Name - A-na")
     st.write("Birth Name - Roh Yuna")
     st.write("Date of Birth - 20,December,2008")
     st.write("Birthplace -   Seoul, South Korea")
     st.write("Position(s) - Rapper, Vocalist, Visual")
     st.write("Height - 171 cm (5'7)")
     st.write("MBTI - ESFP")
     st.write("Blood Type - A")
     st.write("Nationality - Korean")
     st.write("Zodiac Sign - Sagittarius")



     st.markdown(
          "<h1 style='color: green; font-size: 34px;'>Ian</h1>",
          unsafe_allow_html=True)

     st.image("https://i.pinimg.com/1200x/ec/8f/2b/ec8f2b16a19712baeb8e61f52d7e9969.jpg")

     st.write("Stage Name - Ian")
     st.write("Birth Name - Jeong Leean")
     st.write("Date of Birth - 9,October,2009")
     st.write("Birthplace -   Hyehwa-dong, Jongno-gu, Seoul, South Korea")
     st.write("Position(s) - Vocalist, Visual, Center")
     st.write("Height - 165 cm (5'5)")
     st.write("MBTI - ENFP")
     st.write("Blood Type - B")
     st.write("Nationality - Korean")
     st.write("Zodiac Sign - Libra")



     st.markdown(
          "<h1 style='color: orange; font-size: 34px;'>Ye-on</h1>",
          unsafe_allow_html=True)

     st.image("https://i.pinimg.com/736x/9e/d6/4f/9ed64fd2c188b463007337cb4d6fb018.jpg")

     st.write("Stage Name - Ye-on")
     st.write("Birth Name - Kim Nayeon")
     st.write("Date of Birth - 19,April,2010")
     st.write("Birthplace -    Sangbuk-myeon, Yangsan, Gyeongsangnam-do, South Korea")
     st.write("Position(s) - Vocalist, Maknae")
     st.write("Height - 166 cm (5'5)")
     st.write("MBTI - INTJ")
     st.write("Blood Type - a")
     st.write("Nationality - Korean")
     st.write("Zodiac Sign - Aries")


st.markdown(
          "<h1 style='color: yellow; font-size: 34px;'>Bonus!!</h1>",
          unsafe_allow_html=True)

st.write("Some of my H2H favourites photos")

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.image("https://i.pinimg.com/736x/b5/0d/05/b50d05fe0f63b23a38a7ce5756fe9b3d.jpg", use_container_width=True)

with col2:
    st.image("https://i.pinimg.com/1200x/0c/9e/e8/0c9ee89bca158ba3a08f48cb9f35bb90.jpg", use_container_width=True)

with col3:
    st.image("https://i.pinimg.com/736x/f5/27/70/f527700b3ce155512d4d7e4a8dd6b658.jpg", use_container_width=True)

with col4:
    st.image("https://i.pinimg.com/736x/c6/90/8c/c6908c8e2a20141866ac70cd0ec9c27f.jpg", use_container_width=True)

# Second row
col5, col6, col7, col8 = st.columns(4)

with col5:
    st.image("https://i.pinimg.com/736x/a0/b1/0a/a0b10a726662c676b7cdf6a556418cc7.jpg", use_container_width=True)

with col6:
    st.image("https://i.pinimg.com/736x/70/78/6e/70786e59f47c833523ad60a32b632c5f.jpg", use_container_width=True)

with col7:
    st.image("https://i.pinimg.com/736x/b5/3c/80/b53c80a73aa29167e184519bde1591d1.jpg", use_container_width=True)

with col8:
    st.image("https://i.pinimg.com/736x/7d/cf/37/7dcf3712521abb714b4b631d00a2fe55.jpg", use_container_width=True)


st.markdown(
          "<h1 style='color: yellow; font-size: 34px;'>Thanks for visiting</h1>",
          unsafe_allow_html=True)