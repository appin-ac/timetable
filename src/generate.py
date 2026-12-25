from pathlib import Path
import timetables_construction as time_csr
import write_tables as wt_tables
import write_articles as write_articles

def main():

    # 対象のフォルダパスを指定
    folder_path = Path("../data")
    # サブフォルダの Path オブジェクトのリストを取得
    subfolders = [f.name for f in folder_path.iterdir() if f.is_dir()]

    # 時刻表ファイルのデータをリストに格納
    index_info = {}
    time_csr.correct_data_files(subfolders,index_info)
    pd_sta = time_csr.get_station_pulldown(index_info)

    # 駅ごとに時刻表を更新
    for station in subfolders:
        wt_tables.write_page(station, pd_sta, index_info[station])

    # 全ての時刻表のリンクを取得
    timetable_list_all = time_csr.get_timetable_list(index_info)

    # ブログ+お知らせ+index更新
    write_articles.blog_info_update(time_csr.get_station_pulldown(index_info,0), timetable_list_all)

if __name__ == "__main__":
    main()
