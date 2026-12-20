# 1. Tạo DataFrame
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

Ho_ten = ["Nguyễn Văn An", "Trần Thanh Bình",
          "Lê Kim Chi", "Phạm Anh Dũng",
          "Nguyễn Thu Hà", "Trần Ngọc Lan",
          "Lê Hoàng Minh", "Phạm Văn Nam",
          "Nguyễn Thành Phúc", "Trần Thu Trang"]
Chuyen_can = [9, 8, 7, 10, 8, 6, 9, 7, 5, 10]
Giua_ky = [8, 7, 6, 9, 7, 5, 8, 6, 4, 9]
Cuoi_ky = [8, 8, 6, 9, 7, 5, 9, 7, 3, 10]

df = pd.DataFrame({
    "Ho_ten": Ho_ten,
    "Chuyen_can": Chuyen_can,
    "Giua_ky": Giua_ky,
    "Cuoi_ky": Cuoi_ky
})

# 2. Tính điểm tổng kết
df["Tong_ket"] = round(
    df["Chuyen_can"] * 0.2
    + df["Giua_ky"] * 0.3
    + df["Cuoi_ky"] * 0.5, 2
)

# 3. Xếp loại sinh viên
def xep_loai(diem):
    if diem >= 8.5:
        return "Giỏi"
    elif diem >= 7:
        return "Khá"
    elif diem >= 5:
        return "Trung bình"
    else:
        return "Yếu"

ds_xep_loai = []
for diem in df["Tong_ket"]:
    ds_xep_loai.append(xep_loai(diem))

df["Xep_loai"] = ds_xep_loai

# 4. Thống kê điểm sinh viên
diem_tb = df["Tong_ket"].mean()
cao_nhat = df.loc[df["Tong_ket"].idxmax()]
thap_nhat = df.loc[df["Tong_ket"].idxmin()]

so_dat = 0
for diem in df["Tong_ket"]:
    if diem >= 5:
        so_dat = so_dat + 1

# 5. Hiển thị tiêu đề và bảng điểm
st.title("QUẢN LÝ ĐIỂM SINH VIÊN")
st.header("Bảng điểm sinh viên")
st.dataframe(df, hide_index=True)

# 6. Thống kê
st.header("Thống kê kết quả học tập")
st.write("Điểm trung bình của lớp:", round(diem_tb, 2))
st.write("Sinh viên cao nhất:", cao_nhat["Ho_ten"],
         "-", cao_nhat["Tong_ket"])
st.write("Sinh viên thấp nhất:", thap_nhat["Ho_ten"],
         "-", thap_nhat["Tong_ket"])
st.write("Số sinh viên đạt:", so_dat)

# 7. Tra cứu điểm sinh viên bằng Selectbox
st.header("Tra cứu điểm sinh viên")
ten = st.selectbox("Chọn sinh viên", Ho_ten)
sv = df[df["Ho_ten"] == ten].iloc[0]
st.write("Họ và tên:", sv["Ho_ten"])
st.write("Điểm chuyên cần:", sv["Chuyen_can"])
st.write("Điểm giữa kỳ:", sv["Giua_ky"])
st.write("Điểm cuối kỳ:", sv["Cuoi_ky"])
st.write("Điểm tổng kết:", sv["Tong_ket"])
st.write("Xếp loại:", sv["Xep_loai"])

# 8. Biểu đồ cột
st.header("Biểu đồ điểm tổng kết")
fig, ax = plt.subplots(figsize=(10, 6))
ax.barh(df["Ho_ten"], df["Tong_ket"], color="skyblue")
ax.set_title("Điểm tổng kết của 10 sinh viên")
ax.set_xlabel("Điểm tổng kết")
ax.set_ylabel("Họ và tên")
ax.set_xlim(0, 10)
ax.invert_yaxis()
plt.tight_layout()
st.pyplot(fig)
plt.close(fig)

# 9. Thông tin người thực hiện
st.divider()
st.caption("Người thực hiện: Trịnh Võ Thảo My - STT 28")
st.caption("MSSV: 051308004900")
