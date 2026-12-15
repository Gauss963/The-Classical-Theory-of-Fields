# The Classical Theory of Fields

L. D. Landau 與 E. M. Lifshitz，Course of Theoretical Physics 第 2 卷，第四次修訂英譯版。以原掃描本為底本的 A4 LaTeX 重排版。

## 編譯

在這個目錄執行以下指令。Tectonic 首次使用可能需要下載 TeX 套件及字型。

~~~sh
tectonic --keep-logs main.tex
~~~

編譯單章可用 Python 3 標準函式庫和 Tectonic。以下指令輸出 build/part-12.pdf，並沿用全書的章、節與插圖序號。

~~~sh
python3 tools/chapter.py 12
~~~

## 原始碼

- main.tex 控制全書版面、目錄、字型及數學巨集。cover.tex 為直接繪製的 TikZ 封面，封底另見 backcover.tex。
- publication.tex、preface.tex、notation.tex 分別為書名及出版資料、各版序與符號表。
- chapter1.tex 至 chapter14.tex 含正文、註腳、習題及解答。搜尋「% Source PDF 217」可到達掃描第 217 頁，對應原書頁碼 205。
- figures/fig001.tex 至 fig025.tex 為 25 幅獨立 TikZ 插圖。另有三個出版標記檔案。顏色和線型見 main.tex 與 diagram-styles.tex。
- index.tex 採用原書印刷頁碼。選取頁碼可跳至該原頁在重排版中的起點。正文中沿用原書的頁碼引述。目錄使用新版頁碼。

## 校對

完整工作目錄中的 compare.html 搭配 proof/ 使用，可離線依掃描序、章節與圖號比對。網址末尾加上 #397 可直接檢視分類表。左、右方向鍵換頁。原始碼壓縮包只包含排版所需檔案、單章工具與說明，不包含掃描本及校對用圖片。
