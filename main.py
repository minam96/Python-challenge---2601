from flask import Flask, render_template, request, redirect, send_file
from extractors.naver import extract_naver_jobs
from file import save_to_file


app = Flask("JobScrapper")

db = {}


@app.route("/")
def home():
    return render_template("home.html")



@app.route("/search")
def search():
   keyword = request.args.get("keyword")
   if keyword == None:
       return redirect("/")
       
       
   # [수정] 사용자가 입력한 키워드 뒤에 " 아파트"를 자동으로 붙입니다.
    # f"{변수} 문자열" 형식을 사용하면 편리합니다.
   final_keyword = f"{keyword} 아파트"
   if final_keyword in db:
       jobs = db[final_keyword]
   else: 
       jobs = extract_naver_jobs(final_keyword)
       db[final_keyword] = jobs  
   
   return render_template("search.html", keyword=keyword , jobs = jobs)


@app.route("/export")
def export():
    keyword = request.args.get("keyword")
    if keyword ==None:
        return redirect("/")
    final_keyword = f"{keyword} 아파트"
    if final_keyword  not in db:
        return redirect("/search?keyword={keyword}")
    save_to_file(final_keyword, db[final_keyword])
    return send_file(f"{final_keyword}.csv", as_attachment=True)
    
app.run("0.0.0.0")