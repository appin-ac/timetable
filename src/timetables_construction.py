import html
import json
from itertools import groupby
from pathlib import Path
from jinja2 import Environment, FileSystemLoader
from datetime import date

# 時刻表データファイルの一覧を取得
def correct_data_files(subfolders,index_info):
    for station in subfolders:
        folder_pathx = Path("../data/") / station
        json_files = [
            f.stem for f in folder_pathx.iterdir() if f.suffix.lower() == ".json"
        ]

        if len(json_files) == 0:
            return
        station_dict_list = {}
        for year in json_files:
            dict = {}
            with open(
                Path("../data/") / station / f"{year}.json", "r", encoding="utf-8"
            ) as f:
                config = json.load(f)

                dict["line_name"] = html.escape(config.get("line_name", ""))

                dict["station_name"] = html.escape(config.get("station_name", ""))

                direction = config.get("direction", {})
                dict["direction_main"] = html.escape(direction.get("main", ""))
                dict["direction_sub"] = html.escape(direction.get("sub", ""))

                dict["revision_date"] = html.escape(config.get("revision_date", ""))

                ledgends_j = config.get("ledgends", {})

                ledgends_dict = {}
                for k, v in ledgends_j.items():
                    ledgends_dict[k] = html.escape(v)
                dict["ledgends"] = ledgends_dict

            station_dict_list[year] = dict
        index_info[station] = station_dict_list


# プルダウンを作成する

def get_station_pulldown(index_info, depth=1):

    pd_html = "<table class=\"sta_link_list\">\n<tbody>\n"

    line_dict={}
    for station in index_info:

        #print("../data/" + station)

        latest_year = next(reversed(index_info[station]))

        dict = index_info[station][latest_year]

        page_link =  (
            '\t\t<a href="'
            + "." * depth + "./" + station + "/" + latest_year  + '.html">'
            + dict["station_name"] + " "
            + ("（" + dict["direction_sub"] + "）" if dict["direction_sub"] != "" else "")
            + dict["direction_main"]
            + "</a><br>\n"
        )

        line_dict.setdefault(dict["line_name"],[]).append(page_link)

    for line_name,station_list in line_dict.items():
        pd_html += ("<tr>\n\t<td><b>"+line_name+"</b></td>\n\t<td>\n")
        for staion in station_list:
            pd_html += staion
        pd_html +=("\t</td>\n</tr>\n")
    pd_html += ("</tbody>\n</table>\n")

    return pd_html


def get_timetable_list(index_info):
    i = 0
    pd_html = "<details>\n<summary>時刻表一覧（クリックして展開）</summary>\n<p>\n"
    for station in index_info:

        for year in index_info[station].keys():
            i +=1
            print(station+" "+year)
            dict = index_info[station][year]
            pd_html +=  (
                '<a href="'
                + "./" + station + "/" + year  + '.html">'
                + dict["station_name"] + " "
                + ("（" + dict["direction_sub"] + "）" if dict["direction_sub"] != "" else "")
                + dict["direction_main"]+ " "
                + year + "（" 
                +  dict["revision_date"]+ "改正）"
                + "</a><br>\n"
            )
    pd_html +=  f"計{i}件<br></p>\n</details>"
    return pd_html
