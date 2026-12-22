# QUẢN LÝ ĐIỂM SINH VIÊN - STREAMLIT
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# 1. Cấu hình trang web
st.set_page_config(
    page_title="Quản lý điểm sinh viên",
    page_icon="📚",
    layout="wide")

# 2. Tạo DataFrame
data = {
    "Họ tên":["Nguyễn Văn An", "Trần Văn Bình", "Lê Thị Chi", "Nguyễn Nhi", "Hồ Thị Hà","Nguyễn Thị Lan", "Trần Văn Minh", "Võ Văn Nam", "Ưng Hoàng Phúc", "Lê Trang"],
    "Chuyên cần": [9, 8, 7, 10, 8, 6, 9, 7, 8, 10],
    "Giữa kỳ": [8, 9, 6, 9, 7, 5, 8, 7, 8, 9],
    "Cuối kỳ": [8, 8.5, 7, 9, 7.5, 6, 9, 6.5, 8, 9.5]}
df = pd.DataFrame(data)

# 3. Tính điểm tổng kết
df["Tong_ket"] = (0.2 * df["Chuyên cần"]+ 0.3 * df["Giữa kỳ"]+ 0.5 * df["Cuối kỳ"]).round(2)

# 4. Xếp loại sinh viên
def xep_loai(diem):
    if diem >= 8.5:
        return "Giỏi"
    elif diem >= 7:
        return "Khá"
    elif diem >= 5:
        return "Trung bình"
    else:
        return "Yếu"
df["Xep_loai"] = df["Tong_ket"].apply(xep_loai)

# 5. Tiêu đề Web App
st.title("📚 QUẢN LÝ ĐIỂM SINH VIÊN")
st.write("Ứng dụng quản lý và thống kê điểm sinh viên")
st.divider()

# 6. Hiển thị bảng điểm
st.subheader("📋 Bảng điểm sinh viên")
df_hien_thi = df.rename(columns={"Tong_ket": "Tổng kết","Xep_loai": "Xếp loại"})
df_hienthi.insert(0, "STT", range(1, len(df_hienthi) + 1))
st.dataframe(df_hienthi,use_container_width=True,hide_index=True)

# 7. Thống kê điểm
diem_tb = df["Tong_ket"].mean()
cao_nhat = df.loc[df["Tong_ket"].idxmax()]
thap_nhat = df.loc[df["Tong_ket"].idxmin()]
so_dat = (df["Tong_ket"] >= 5).sum()
st.subheader("📊 Thống kê kết quả học tập")
col1, col2, col3, col4 = st.columns(4)
col1.metric("Điểm trung bình", round(diem_tb, 2))
col2.metric("Điểm cao nhất", cao_nhat["Tong_ket"])
col3.metric("Điểm thấp nhất", thap_nhat["Tong_ket"])
col4.metric("Số sinh viên đạt", int(so_dat))
st.write("**Sinh viên điểm cao nhất:**", cao_nhat["Họ tên"])
st.write("**Sinh viên điểm thấp nhất:**", thap_nhat["Họ tên"])
st.divider()

# 8. Chọn sinh viên
st.subheader("🔎 Tra cứu điểm sinh viên")
ten_sv = st.selectbox("Chọn sinh viên:",
    df["Họ tên"])
sv = df[df["Họ tên"] == ten_sv].iloc[0]
st.write("### Kết quả học tập:", ten_sv)
col1, col2, col3 = st.columns(3)
col1.metric("Chuyên cần", sv["Chuyên cần"])
col2.metric("Giữa kỳ", sv["Giữa kỳ"])
col3.metric("Cuối kỳ", sv["Cuối kỳ"])
st.metric("Điểm tổng kết", sv["Tong_ket"])
st.write("**Xếp loại:**", sv["Xep_loai"])
st.divider()

# 9. Vẽ biểu đồ cột
st.subheader("📈 Biểu đồ điểm tổng kết")
fig, ax = plt.subplots(figsize=(10, 5))
ax.bar(df["Họ tên"], df["Tong_ket"])
ax.set_title("Điểm tổng kết của 10 sinh viên")
ax.set_xlabel("Họ tên sinh viên")
ax.set_ylabel("Điểm tổng kết")
ax.set_ylim(0, 10)
plt.xticks(rotation=45)
plt.tight_layout()
st.pyplot(fig)

# 10. Thông tin người tạo
st.divider()
st.caption("Người thực hiện: Nguyễn Hoàn Ân Nhi")
st.caption("MSSV: 082308011202")
