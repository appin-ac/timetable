from pathlib import Path
import markdown
from jinja2 import Environment, FileSystemLoader
from datetime import date

### ファイルの置かれているフォルダをカレントディレクトリに
BASE_DIR = Path(__file__).resolve().parent

ROOT = BASE_DIR.parent
BLOG_DATA_DIR = ROOT / "articles"
INFO_DATA_DIR = ROOT / "information"
BLOG_DIR = ROOT / "docs" / "blog"
INFO_DIR = ROOT / "docs" / "info"
env = Environment(
    loader=FileSystemLoader(ROOT/"src"),
    autoescape=True,
)

index_template = env.get_template("template_index.html")

article_template = env.get_template("article.html")

def blog_info_update(pulldown_part, all_list):
    # ブログ記事の更新
    articles = articles_update(BLOG_DATA_DIR, BLOG_DIR)
    # お知らせ記事の更新
    info_articles = articles_update(INFO_DATA_DIR, INFO_DIR)

    # index ページ書き込み
    html = index_template.render(
        pulldown_main=pulldown_part,
        articles=articles,
        info_articles=info_articles
        # , all_timetable_link=all_list
    )
    output_path = ROOT / "docs" / "index.html"
    output_path.write_text(html, encoding="utf-8")


def articles_update(DIR_IN, DIR_OUT):
    articles = []
    for path in sorted(DIR_IN.glob("*.md")):
        article = load_article(path)
        articles.append(article)
    
        html = article_template.render(
            title=article["title"],
            date=article["date"],
            body=article["body"],
        )

        output_path = DIR_OUT / article["url"]
        output_path.write_text(html, encoding="utf-8")
    
        # 日付の新しい順。同じ日付ならファイル名順
        articles.sort(
            key=lambda article: (
                article["parsed_date"],
                article["filename"],
            ),
            reverse=True,
        )
    return articles

## path のjsonファイルを読み込んで辞書を返す
def load_article(path):
    #print(path)
    """Markdownファイルからメタデータと本文を読み込む。"""
    source = path.read_text(encoding="utf-8")

    if not source.startswith("---\n"):
        raise ValueError(f"フロントマターがありません: {path.name}")

    parts = source.split("---", 2)
    if len(parts) != 3:
        raise ValueError(f"フロントマターが不正です: {path.name}")

    metadata = {}

    for line in parts[1].strip().splitlines():
        key, separator, value = line.partition(":")
        if not separator:
            raise ValueError(f"メタデータが不正です: {line}")

        metadata[key.strip()] = value.strip()

    title = metadata.get("title")
    date_text = metadata.get("date")

    if not title or not date_text:
        raise ValueError(f"title と date は必須です: {path.name}")

    # 日付形式と実在する日付を検証する
    parsed_date = date.fromisoformat(date_text)
    date_text = parsed_date.isoformat()

    body_source = parts[2].strip()
    body = markdown.markdown(body_source)
    if ("information" in str(path)):
        return {
            "title": title,
            "date": date_text,
            "parsed_date": parsed_date,
            "body": body,
            "url": f"{path.stem}.html",
            "url_x": f"./info/{path.stem}.html",
            "filename": path.stem,
        }

    else :
        return {
            "title": title,
            "date": date_text,
            "parsed_date": parsed_date,
            "body": body,
            "url": f"{path.stem}.html",
            "url_x": f"./blog/{path.stem}.html",
            "filename": path.stem,
        }