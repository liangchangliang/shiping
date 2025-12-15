import streamlit as st

# 页面基础配置
st.set_page_config(
    page_title="无敌少侠 播放页面",
    page_icon="🎬",
    layout="wide"  # 宽屏布局，适配视频展示
)

# ---------------------- 数据准备 ----------------------
# 定义《无敌少侠》视频数据
video_data = {
    1: {
        "title": "无敌少侠 第一季",
        "episode": "第1集",
        "video_url": "https://upos-sz-mirrorcos.bilivideo.com/upgcxcode/89/57/34588655789/34588655789-1-192.mp4?e=ig8euxZM2rNcNbRVhwdVhwdlhWdVhwdVhoNvNC8BqJIzNbfq9rVEuxTEnE8L5F6VnEsSTx0vkX8fqJeYTj_lta53NCM=&mid=0&gen=playurlv3&deadline=1765769180&uipk=5&oi=144233936&os=estgcos&og=cos&platform=html5&nbs=1&trid=892b33054ef1477b848438c08f93f32h&upsig=efdcae877b74d7889deeaa8c304cde2c&uparams=e,mid,gen,deadline,uipk,oi,os,og,platform,nbs,trid&bvc=vod&nettype=0&bw=631478&f=h_0_0&agrr=1&buvid=&build=0&dl=0&orderid=0,1",  # 替换为实际视频链接/本地路径
        "description": "马克·格雷森开始显现超级英雄的能力，在父亲全能侠的指导下训练，首次执行任务却遭遇外星怪物袭击，险些丧命。"
    },
    2: {
        "title": "无敌少侠 第一季",
        "episode": "第2集",
        "video_url": "https://upos-sz-mirrorcos.bilivideo.com/upgcxcode/85/37/28841543785/28841543785-1-192.mp4?e=ig8euxZM2rNcNbR1nwdVhwdlhWR3hwdVhoNvNC8BqJIzNbfq9rVEuxTEnE8L5F6VnEsSTx0vkX8fqJeYTj_lta53NCM=&uipk=5&platform=html5&trid=b77f8fd0d500434593908856ae14a31O&mid=0&gen=playurlv3&os=zosbv&deadline=1765770171&oi=1385955528&nbs=1&og=hw&upsig=669cc4bed17ec2ca2e750c319bf8b305&uparams=e,uipk,platform,trid,mid,gen,os,deadline,oi,nbs,og&bvc=vod&nettype=1&bw=946018&agrr=1&buvid=&build=7330300&dl=0&f=O_0_0&orderid=0,3",
        "description": "马克加入全球防卫局，结识原子伊娃等英雄，同时全能侠在执行任务时的异常行为让马克产生怀疑，反派机器人开始策划阴谋。"
    },
    3: {
        "title": "无敌少侠 第一季",
        "episode": "第3集",
        "video_url": "https://upos-sz-mirrorcos.bilivideo.com/upgcxcode/50/86/34557988650/34557988650-1-192.mp4?e=ig8euxZM2rNcNbRVhwdVhwdlhWdVhwdVhoNvNC8BqJIzNbfq9rVEuxTEnE8L5F6VnEsSTx0vkX8fqJeYTj_lta53NCM=&oi=144233936&platform=html5&trid=2b2fe6a979a8420b9c7ca8eae1b9d1bO&os=08hbv&og=hw&deadline=1765770231&uipk=5&mid=0&nbs=1&gen=playurlv3&upsig=c05a82938d0db45b5cc5cc4052dede7e&uparams=e,oi,platform,trid,os,og,deadline,uipk,mid,nbs,gen&bvc=vod&nettype=1&bw=490645&f=O_0_0&agrr=1&buvid=&build=7330300&dl=0&orderid=0,3",
        "description": "马克与原子伊娃执行救援任务时产生分歧，全能侠突然暴露出真实身份和目的，对地球英雄展开残酷屠杀，马克的世界观崩塌。"
    },
    4: {
        "title": "无敌少侠 第一季",
        "episode": "第4集",
        "video_url": "https://upos-sz-mirrorcos.bilivideo.com/upgcxcode/29/69/34551496929/34551496929-1-192.mp4?e=ig8euxZM2rNcNbRVhzdVhwdlhWdzhwdVhoNvNC8BqJIzNbfq9rVEuxTEnE8L5F6VnEsSTx0vkX8fqJeYTj_lta53NCM=&mid=0&deadline=1765770412&uipk=5&oi=144233936&platform=html5&gen=playurlv3&os=estgcos&trid=e89c066fc5bb463d9c5704efe364308O&nbs=1&og=hw&upsig=8ac6399df45b6e798346db89a83c2c7a&uparams=e,mid,deadline,uipk,oi,platform,gen,os,trid,nbs,og&bvc=vod&nettype=1&bw=826365&dl=0&f=O_0_0&agrr=1&buvid=&build=7330300&orderid=0,3",
        "description": "马克为阻止父亲的暴行与其展开殊死搏斗，全球防卫局残余成员集结反击，原子伊娃的秘密能力成为对抗全能侠的关键。"
    }
}

# 《无敌少侠》演职人员数据（图文）
cast_data = [
    {"name": "史蒂文·元", "role": "配音 马克·格雷森/无敌少侠", "img_url": "https://example.com/stevenyeun.jpg"},
    {"name": "J·K·西蒙斯", "role": "配音 诺兰·格雷森/全能侠", "img_url": "https://example.com/jksimmons.jpg"},
    {"name": "塞斯·罗根", "role": "配音 艾伦·吴/怪兽女孩", "img_url": "https://example.com/sethrogen.jpg"},
    {"name": "吴珊卓", "role": "配音 黛博拉·格雷森", "img_url": "https://example.com/sandraoh.jpg"}
]

# 《无敌少侠》剧集总介绍
total_intro = """
《无敌少侠》（Invincible）改编自罗伯特·柯克曼创作的同名漫画，讲述了少年马克·格雷森在17岁时觉醒超级能力，
跟随父亲——地球最强英雄全能侠学习如何成为一名超级英雄。然而随着剧情推进，马克逐渐发现父亲所属的维特拉姆星人
并非守护地球的英雄，而是意图殖民地球的侵略者，父子二人因此走向对立，马克在残酷的现实中成长，
肩负起保护地球和家人的重任。该剧以黑暗写实的风格、紧凑的剧情和深刻的人物刻画著称，是成人向超级英雄动画的经典之作。
"""

# ---------------------- 页面布局 ----------------------
# 1. 标题区域
st.title(f"{video_data[1]['title']}")
st.caption("成人向超级英雄动画 | 第一季共8集")
st.divider()

# 2. 视频切换与播放区域
st.subheader("视频播放")
# 选择集数的按钮（横向排列）
col_btns = st.columns(len(video_data))
selected_episode = 1  # 默认选中第1集

# 生成集数选择按钮
for idx, (ep_num, ep_info) in enumerate(video_data.items()):
    with col_btns[idx]:
        if st.button(ep_info["episode"], key=f"btn_{ep_num}"):
            selected_episode = ep_num

# 展示选中集数的视频和简介
current_video = video_data[selected_episode]
st.video(current_video["video_url"])  # 播放视频
st.write(f"**{current_video['episode']}简介**：{current_video['description']}")
st.divider()

# 3. 剧集总介绍区域
st.subheader("剧集总介绍")
st.write(total_intro)
st.divider()



# 隐藏Streamlit默认的页脚
hide_streamlit_style = """
            <style>
            #MainMenu {visibility: hidden;}
            footer {visibility: hidden;}
            header {visibility: hidden;}
            </style>
            """
st.markdown(hide_streamlit_style, unsafe_allow_html=True)
