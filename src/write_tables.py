import csv
import html
import json
from itertools import groupby
from pathlib import Path

### station の各年の時刻表をまとめて更新
def write_page(station, pd_sta, dict_station):
    # csv読み込み
    folder_path1 = Path("../data") / station
    excel_files = [
        f.stem for f in folder_path1.iterdir() if f.suffix.lower() in [".csv"]
    ]
    
    # テンプレート読み込み
    with open("template_timetable.html", "r", encoding="utf-8") as f:
        template = f.read()
    pd_year = '<div style="text-align: center;">\n<select onchange="if(this.value) location.href=this.value;">\n<option value="">他の年の時刻表を見る</option>\n'

    # 年選択プルダウン作成
    for csv_file in excel_files:
        pd_year += (
            '\t<option value="../'
            + station
            + "/"
            + csv_file
            + '.html">'
            + csv_file
            + "</option>\n"
        )

    pd_year += "</select>\n<br>\n</div>\n"

    # 時刻表作成
    for year in excel_files:
        css_name = "<link href=\"../css/common.css\" rel=\"stylesheet\" type=\"text/css\" media=\"all\">\n"
                
        if "ひなた" in year:
            css_name+="<link href=\"../css/style_hinata.css\" rel=\"stylesheet\" type=\"text/css\" media=\"all\">"
        else :
            css_name +="<link href=\"../css/style_timetable.css\" rel=\"stylesheet\" type=\"text/css\" media=\"all\">"
                    
        html_codes = (
            get_head(station, year, dict_station[year])
            + pd_year
            + get_table(station, year, dict_station[year])
        )

        final_html = template.format(insert=html_codes, station_pulldown=pd_sta,css_info=css_name)

        # フォルダが存在しない場合のみ作成
        doc_path = Path("../docs/" + station)
        doc_path.mkdir(parents=True, exist_ok=True)

        # ファイルへの書き出し（encoding="utf-8" を必ず指定）
        with open(
            Path("../docs") / station / f"{year}.html", "w", encoding="utf-8"
        ) as f:
            f.write(final_html)


def get_head(station, year, dict):
    head_codes = (
        '<div style="text-align: center;"><h1>'
        + dict["line_name"]
        + "　"
        + dict["station_name"]
        + "　時刻表</h1>"
        + dict["revision_date"]
        + "改正</div>\n"
    )

    return head_codes


def get_table(station, year, book_dict):
    keys = ["local", "express", "hinata", "linear", "rapid"]
    counter = [0 for x in keys]
    typename = ["普通", "特急", "ひなたフェス臨時", "ライナー", "快速"]
    kind_flag =  dict(zip(keys, counter))
    kind_name = dict(zip(keys, typename))

    ### json（メタデータ）の読み込み
    with open(f"../data/{station}/{year}.json", "r", encoding="utf-8") as f:
        config = json.load(f)

    ### CSVの読み込み
    # Excelで書くとBOMがつくから -sig をつける
    with open(f"../data/{station}/{year}.csv", "r", encoding="utf-8-sig") as f:
        reader = csv.DictReader(f)
        # groupbyを使うために hour でソート状態を保証（通常は整列済み）
        rows = list(reader)

    ### HTML 生成
    table_codes = (
        '<table class="timetable">\n<thead>\n<tr>\n<th  scope="col">時</th><th scope="col">'
        + book_dict["direction_main"]
        + "</th></tr></thead>\n<tbody>\n"
    )

    # hour ごとにグループ化
    for hour, group in groupby(rows, key=lambda x: x["hour"]):
        table_codes += f'<tr>\n\t<td class="hour">{hour}</td>\n\t<td class="minutes">\n'
        for t in group:
            train_type=html.escape(t["color"])
            # 種別の凡例のため
            if(train_type in keys):
                kind_flag[train_type]+=1
            elif(train_type ==""):
                kind_flag["local"]+=1
            
            type_span = f'<span class="type">{html.escape(t["type"])}</span>'
            ## 行先
            dest_span = f'<span class="dest">{html.escape(t["dest"])}{html.escape(t["rem"])}</span>'
            ## 
            table_codes += f'\t\t<span class="time-item {t["color"]}"><span class="num">{str(html.escape(t["minute"])).zfill(2)}</span><span class="labels">{type_span}{dest_span}</span></span>\n'
        table_codes += "\t</td>\n</tr>\n"
    table_codes += '<tr><td colspan="2">\n'  

    ## 凡例のテーブル
    table_codes += (
        '<table class="legends"><thead><tr>\n<th  colspan="2">備考</th></tr>\n<tr><th colspan="2">'
    )
    for train_type in keys:
        if (kind_flag[train_type]>0):
                table_codes += (f'<span class="{train_type} ">00 {kind_name[train_type]} </span>')
    table_codes += ("</th>\n")
    table_codes += (
        '</tr></thead><tbody>\n<tr>'
    )

    ## 凡例の表示
    for k, v in book_dict["ledgends"].items():
        table_codes += "<tr><td>" + k + "</td><td>" + v + "</td>\n</tr>\n"
    table_codes += "</tbody></table></td></tr>\n"

    table_codes += "</tbody>\n</table>"

    return table_codes
