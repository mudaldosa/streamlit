import streamlit as st
import seaborn as sns
import pandas as pd
import matplotlib.pyplot as plt

# 1. 데이터 불러오기 및 병합
df_a = pd.read_json(r'heart_failure_a.json')
df_b = pd.read_json(r'heart_failure_b.json')
df = pd.merge(df_a, df_b, on='person_id', how='inner')

# 2. 기본 분석 시각화
st.header('1. 심부전 임상 데이터 분석')
st.write('심박출률과 연령에 따른 사망 분포를 확인합니다.')
g = sns.jointplot(data=df, x='ejection_fraction', y='age', hue='DEATH_EVENT')
st.pyplot(g.figure)

# 3. 흡연 여부에 따른 조건부 그래프 
st.divider() 
st.header('2. 흡연 상태별 혈소판 분석')
smoking_status = st.radio("상태 선택", ["흡연", "비흡연"])

fig, ax = plt.subplots()

if smoking_status == "흡연":
    st.write("흡연자 그룹 분석 결과")

    smoke_df = df[df['smoking'] == 1]
    sns.violinplot(data=smoke_df, x='DEATH_EVENT', y='platelets', color='salmon', ax=ax)
else:
    st.write("**비흡연자 그룹** 분석 결과")
    non_smoke_df = df[df['smoking'] == 0]
    sns.violinplot(data=non_smoke_df, x='DEATH_EVENT', y='platelets', color='skyblue', ax=ax)
    
st.pyplot(fig)

# 4. 심박출률 범위 필터링 (Slider)
st.divider()
st.header('3. 심박출률 구간별 데이터 필터링')
ran = st.slider("분석하고 싶은 심박출률(ejection_fraction) 범위를 선택하세요", 0., 80., (0., 80.))

# 슬라이더 값에 따른 데이터 필터링
df_filtered = df[(df['ejection_fraction'] >= ran[0]) & (df['ejection_fraction'] <= ran[1])]

fig, ax = plt.subplots()
sns.histplot(data=df_filtered, x='time', bins=20, hue='DEATH_EVENT', ax=ax)
ax.set_title(f'EF {ran[0]}% ~ {ran[1]}% 구간의 관찰 시간')
st.pyplot(fig)