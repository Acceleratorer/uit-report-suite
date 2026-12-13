"""Generate self-contained, explicitly synthetic, reproducible report examples."""
import argparse
import csv
import json
from pathlib import Path
import shutil
import subprocess
import sys
from scaffold import scaffold
from student_config import write_metadata
from demo_experiments import EXPERIMENTS

TITLES = {"lab-report":"Thao tác danh sách với Python",
          "classic-technical":"Pipeline kiểm tra dữ liệu đầu vào",
          "scientific-article":"So sánh hồi quy tuyến tính với dự đoán trung bình"}


def body(profile, d):
    if profile == "lab-report":
        return r"""\section{Mục tiêu}
Thực hành sắp xếp danh sách, tính tổng và trung bình bằng thư viện chuẩn Python.
Dữ liệu trong ví dụ được tạo thủ công, không phải dữ liệu của môn học.
\section{Môi trường và phương pháp}
Chạy Python 3.10 trở lên. Hàm \texttt{sorted} tạo danh sách mới, hàm \texttt{sum}
tính tổng và \texttt{statistics.mean} tính trung bình. Chương trình lưu kết quả vào JSON.
\section{Kết quả}
Danh sách đầu vào: """ + str(d["inputs"]) + r""". Danh sách đã sắp xếp:
""" + str(d["sorted"]) + r""".
\begin{table}[ht]
\centering
\caption{Kết quả tính toán trên dữ liệu minh họa}
\begin{tabular}{lr}\toprule Đại lượng & Giá trị \\\midrule
Tổng & """ + str(d["sum"]) + r"""\\
Trung bình & """ + f'{d["mean"]:.3f}' + r"""\\
\bottomrule\end{tabular}
\end{table}

Các điều kiện thứ tự tăng không nghiêm ngặt, bảo toàn phần tử và tổng được kiểm tra trong script.
\section{Nhận xét}
Sắp xếp thay đổi thứ tự nhưng không thay đổi tập đa phần tử. Ví dụ chỉ gồm sáu phần tử,
chưa đánh giá độ phức tạp thực nghiệm trên dữ liệu lớn.
"""
    if profile == "classic-technical":
        rows = "\n".join(f'{row["id"]} & {row["value"]} \\\\' for row in d["accepted"])
        return r"""\chapter{Cơ sở lý thuyết}
Kiểm tra dữ liệu đầu vào giúp ngăn bản ghi sai kiểu hoặc trùng định danh đi vào bước xử lý.
Ví dụ chỉ minh họa một quy tắc nghiệp vụ: giá trị nguyên không âm, định danh duy nhất.
\chapter{Mô hình triển khai}
Pipeline gồm ba bước: đọc danh sách bản ghi tổng hợp, kiểm tra kiểu và miền giá trị,
sau đó phân loại bản ghi hợp lệ hoặc bị loại. Không cần máy chủ hay dịch vụ bên ngoài.
\chapter{Hiện thực}
Script sử dụng tập hợp để lưu các định danh đã chấp nhận. Bản ghi sai kiểu hoặc âm
bị loại trước; bản ghi hợp lệ nhưng trùng định danh cũng bị loại. Mỗi bản ghi được ghi nhận đúng một lần.
\chapter{Kết quả và hướng phát triển}
Chương trình nhận """ + str(len(d["inputs"])) + " bản ghi, chấp nhận " + str(len(d["accepted"])) + \
            " và loại " + str(len(d["rejected"])) + r""".
\begin{table}[ht]
\centering\caption{Các bản ghi hợp lệ}
\begin{tabular}{lr}\toprule ID & Giá trị \\\midrule
""" + rows + r"""
\bottomrule\end{tabular}
\end{table}

Các kiểm tra về tính duy nhất, miền giá trị và số lượng bản ghi được lưu trong JSON.
Hệ thống chỉ là ví dụ cục bộ; chưa có API, lưu trữ bền vững hay kiểm thử tải.
"""
    rows = "\n".join(f"{x} & {y} & {p:.3f} & {b:.3f} \\\\"
                    for (x,y),p,b in zip(d["test"],d["predictions"],d["baseline_predictions"]))
    return r"""\section{Giới thiệu}
Ví dụ nghiên cứu minh họa quy trình tách dữ liệu, xây dựng baseline và đánh giá hồi quy.
Toàn bộ dữ liệu được sinh theo công thức, không đại diện cho một nghiên cứu khoa học thực tế.
\section{Phát biểu bài toán và dữ liệu}
Dữ liệu gồm các cặp $(x,y)$ với $y=2x+1+(-1)^x$. Tập huấn luyện gồm $x=0,\ldots,7$,
tập kiểm tra gồm $x=8,\ldots,11$. Hai tập không trùng giá trị đầu vào.
\section{Phương pháp}
Baseline dự đoán trung bình nhãn huấn luyện. Hồi quy bình phương tối thiểu (OLS)
ước lượng hệ số góc và hệ số chặn chỉ từ tập huấn luyện:
\[
a=\frac{\sum_i(x_i-\bar x)(y_i-\bar y)}{\sum_i(x_i-\bar x)^2},\qquad b=\bar y-a\bar x.
\]
Sai số tuyệt đối trung bình (MAE) được tính trên tập kiểm tra:
\[
\mathrm{MAE}=\frac{1}{n}\sum_{i=1}^n |y_i-\hat y_i|.
\]
\section{Kết quả thực nghiệm}
Hệ số góc ước lượng là """ + f'{d["slope"]:.3f}' + ", hệ số chặn là " + f'{d["intercept"]:.3f}' + r""".
\begin{table}[ht]
\centering\caption{Dự đoán trên tập kiểm tra tổng hợp}
\begin{tabular}{rrrr}\toprule $x$ & $y$ & OLS & Baseline \\\midrule
""" + rows + r"""
\bottomrule\end{tabular}
\end{table}

MAE của OLS là """ + f'{d["mae_ols"]:.3f}' + ", của baseline là " + f'{d["mae_baseline"]:.3f}' + r""".
\section{Kết luận}
Trong ví dụ cụ thể này, OLS khai thác quan hệ tuyến tính nên phù hợp hơn dự đoán hằng số.
Tập kiểm tra chỉ có bốn điểm và được sinh từ cùng một công thức; không suy rộng kết quả
sang dữ liệu thực hoặc khẳng định khả năng tổng quát hóa.
"""


def create_demo(profile, output):
    output = Path(output).resolve()
    scaffold(profile, output)
    write_metadata(output, {"title":TITLES[profile],"short_title":"Ví dụ tổng hợp",
        "course":"DEMO - Không phải bài nộp","faculty":"Ví dụ cộng đồng UIT",
        "author":"Tác giả minh họa (không phải sinh viên thật)",
        "instructor":"Không áp dụng","group":"Demo tổng hợp","date":"Bản minh họa"})
    script = output / "evidence/run_demo.py"
    shutil.copyfile(Path(__file__).with_name("demo_experiments.py"), script)
    results = output / "evidence/results.json"
    subprocess.run([sys.executable,str(script),profile,str(results)],check=True)
    d = json.loads(results.read_text(encoding="utf-8"))
    if not all(d["checks"].values()):
        raise RuntimeError("Demo checks failed")
    (output/"sections/body.tex").write_text(body(profile,d),encoding="utf-8")
    (output/"sections/abstract.tex").write_text(
        "Ví dụ tổng hợp nhằm minh họa quy trình trình bày và tái lập kết quả. "
        "Mọi dữ liệu được tạo bởi script đi kèm, không phải kết quả của sinh viên hay giảng viên.",
        encoding="utf-8")
    with (output/"evidence/claim_ledger.csv").open("w",newline="",encoding="utf-8") as stream:
        w=csv.writer(stream)
        w.writerow(["claim","source","locator","version","value","status","notes"])
        for key,value in d.items():
            w.writerow([key,"evidence/results.json",key,"synthetic-demo-v1",
                        json.dumps(value,ensure_ascii=False),"verified","Computed on synthetic inputs; no real student claims"])
    (output/"HANDOFF.md").write_text(
        f"# Synthetic demo: {profile}\n\nExecuted evidence/run_demo.py; checks passed.\n"
        "Not a student submission. Visual QA and any PDF build must be verified separately.\n"
        f"Reproduce: python evidence/run_demo.py {profile} evidence/recomputed.json\n",
        encoding="utf-8")
    return output/"main.tex"


if __name__ == "__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("profile",choices=EXPERIMENTS)
    p.add_argument("output",type=Path)
    a=p.parse_args()
    print(create_demo(a.profile,a.output))
