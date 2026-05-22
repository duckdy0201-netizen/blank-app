import streamlit as st
import matplotlib.pyplot as plt
import matplotlib.font_manager as font_manager
import seaborn as sns
import plotly.express as px
import pandas as pd
from pathlib import Path


def set_korean_font():
    font_path = Path(__file__).resolve().parents[1] / 'fonts' / 'NotoSansKR-Bold.ttf'
    if font_path.exists():
        font_manager.fontManager.addfont(str(font_path))
        plt.rcParams['font.family'] = 'Noto Sans KR'
        plt.rcParams['font.sans-serif'] = ['Noto Sans KR']
    else:
        plt.rcParams['font.family'] = 'sans-serif'
        plt.rcParams['font.sans-serif'] = ['NanumGothic', 'AppleGothic', 'Malgun Gothic', 'DejaVu Sans']
    plt.rcParams['axes.unicode_minus'] = False


def main():
    st.title('그래프 예시')
    st.markdown('### 1. Matplotlib 선 그래프')

    set_korean_font()
    months = ['1월', '2월', '3월', '4월', '5월', '6월']
    sales = [100, 120, 150, 130, 170, 200]

    fig, ax = plt.subplots()
    ax.plot(months, sales, marker='o', linestyle='-', color='#2E86AB', linewidth=2)
    ax.set_title('월별 매출 추이')
    ax.set_xlabel('월')
    ax.set_ylabel('매출 (단위: 만원)')
    ax.grid(True, linestyle='--', alpha=0.5)
    st.pyplot(fig)

    st.markdown('### 2. Seaborn 막대 그래프')
    sns.set_style('whitegrid')

    product_data = pd.DataFrame({
        '상품': ['사과', '바나나', '체리', '포도', '오렌지'],
        '판매량': [120, 150, 90, 110, 130]
    })

    fig2, ax2 = plt.subplots()
    sns.barplot(x='상품', y='판매량', data=product_data, palette='pastel', ax=ax2)
    ax2.set_title('상품별 판매량')
    ax2.set_xlabel('상품')
    ax2.set_ylabel('판매량 (건)')
    st.pyplot(fig2)

    st.markdown('### 3. Plotly 원형 그래프')
    category_data = pd.DataFrame({
        '카테고리': ['기술', '생활', '패션', '식품'],
        '비율': [35, 25, 20, 20]
    })

    fig3 = px.pie(
        category_data,
        names='카테고리',
        values='비율',
        title='카테고리별 비율',
        hole=0.4
    )
    fig3.update_traces(textposition='inside', textinfo='percent+label')
    fig3.update_layout(
        title={'text': '카테고리별 비율', 'x': 0.5},
        legend_title_text='카테고리'
    )
    st.plotly_chart(fig3, use_container_width=True)

    st.markdown('### 4. Plotly 선 그래프')
    temp_data = pd.DataFrame({
        '요일': ['월', '화', '수', '목', '금', '토', '일'],
        '기온': [18, 20, 22, 21, 23, 24, 22]
    })

    fig4 = px.line(
        temp_data,
        x='요일',
        y='기온',
        title='요일별 기온',
        markers=True
    )
    fig4.update_layout(
        xaxis_title='요일',
        yaxis_title='기온 (°C)',
        title={'x': 0.5}
    )
    st.plotly_chart(fig4, use_container_width=True)

    st.markdown('이 페이지는 matplotlib, seaborn, plotly를 사용한 한글 그래프 예시를 보여줍니다.')


if __name__ == '__main__':
    main()
