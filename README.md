# confana

[日本語](#日本語) · [English](#english)

## 日本語

学会の論文一覧からタイトルと著者を取得し、著者別・年別の発表件数やタイトル中のキーワード頻度を集計する Python パッケージです。Google Scholar の研究者プロフィールも取得できます。

### セットアップ

```sh
python -m pip install requests beautifulsoup4 selenium matplotlib
python -m pip install openreview-py  # OpenReview を使う場合
```

Selenium を使う処理は Microsoft Edge と、実行ディレクトリの `./msedgedriver` を参照します。`Gscholar()` はコード内の Edge プロファイルも参照します。OpenReview の認証情報は環境変数 `OPENREVIEW_USERNAME` と `OPENREVIEW_PASSWORD` から読み込み、未設定の項目は実行時に入力します。

### 使い方

`confana` の親ディレクトリから Python を実行します。以下は NeurIPS 2022 の論文取得と著者の集計例です。

```python
from confana import parseATlist, parseUrl, set_param

site = "https://openreview.net/group?id=NeurIPS.cc/2022/Conference"
params = set_param(site, "NeurIPS", 2022, 2022, 1, 5)
parser = parseUrl(params, "2022")
ok, authors, titles, oral, spotlight, poster = parser.parseOpenReview(site)

if ok is True and titles:
    matching_authors, _, _, _, total, matching_papers = (
        parseATlist(titles, authors).selectJP()
    )
    print(f"判定に一致した著者の延べ人数: {len(matching_authors)}")
    print(f"該当著者を含む論文: {matching_papers}/{total}")
```

### 取得処理（`parseUrl.py`）

`parseUrl(params, "2022")` は会議名に年を連結します。`params.conf_prefix` が `ECCV2024` のように年を含む場合は `parseUrl(params)` を使えます。論文取得の基本の戻り値は `(ok, 論文ごとの著者リスト, タイトル一覧)` です。発表区分を扱う関数は、末尾に口頭・スポットライト・ポスターの件数を返します。成功時の `ok` は `True`、失敗時は関数により `False` または `-1` です。

| 関数 | 取得元と処理 |
| --- | --- |
| `parseCVF()` / `parseCVFsite(url)` | CVPR・ICCV などの CVF Open Access。前者は会議の一覧ページをたどり、後者は指定ページを解析します。 |
| `parsePapercept(url)` | PaperCept の会議プログラム。ICRA の奇数年や IROS などの著者・タイトルを取得します。 |
| `parseACL(url)` | ACL Anthology の ACL・EMNLP などの著者・タイトルを取得します。 |
| `parseOpenReview(url)` | `?id=<会議ID>` を含むグループ URL を指定します。NeurIPS 2021・2022 のメイン会議は API v1 の `Blind_Submission`、その他は API v2 の `Submission` を使います。詳細は `openreview_rows` に格納します。 |
| `parseNeurIPS2026(url=...)` | NeurIPS 公式バーチャルサイトの Sydney・Atlanta・Paris の全トラックを統合し、重複を除いて発表区分を集計します。詳細は `neurips2026_rows`、取得元は `neurips2026_sources`、網羅性の確認結果は `neurips2026_completeness` に格納します。 |
| `parseECVA(url=...)` | ECVA の論文一覧から会議名に指定した ECCV の年だけを読み込みます。現行実装では一覧の解析完了時に発表区分の件数をすべて 0 とした6要素を返し、取得や解析のエラー時は `(False, [], [])` を返します。 |
| `parseECVAnet(url)` | ECCV のバーチャルサイトから公開 JSON を取得し、発表区分を集計します。所属や ECVA の識別子を含む詳細は `eccvanet_rows` に格納します。 |
| `parsePMLR(url, classifications=None)` | CoRL などの PMLR 巻 URL（`/v<巻番号>/`）を解析します。発表区分が不明な論文も一覧に含め、`pmlr_unknown_count` に別集計します。`classifications` は論文 URL をキーとし、`category`（`oral` または `poster`）と根拠の `source_url` を指定します。 |
| `Gscholar(maxpage)` | `params.site` の Google Scholar 一覧を最大 `maxpage` ページ読み込み、`(ok, 名前, プロフィールリンク, 所属, 被引用数)` を返します。 |
| `GscholarInd(names, nmlinks)` | 各プロフィールで先頭著者表記が本人の名前と一致する最初の掲載論文を探し、`(ok, {名前: その論文の被引用数})` を返します。 |
| `csvwrite(fname, *lists)` | 各リストを列として UTF-8 の CSV に出力します。行数は最短のリストにそろいます。 |

OpenReview の API v1 では、採択済みで発表区分が取得できない論文をポスターに計上します。API v2 の取得が空の場合も `ok=True` を返すため、件数はタイトル一覧で確認します。NeurIPS 2026 の公式サイト経由では、一覧にあるイベントが取得データに欠けている場合に失敗を返します。

内部では `beautifulsoup(url)` が HTML を取得し、`selenium()` と `selenium_sub(url, pt)` がブラウザーでページや発表区分ごとのタブを読み込みます。`IEEERAS(url)` には IEEE Xplore 用の処理がありますが、現行の `selenium()` と呼び出し引数が一致していないため、利用には修正が必要です。

### 集計・設定

| モジュールと関数 | 処理と戻り値 |
| --- | --- |
| `setParam.py` の `set_param(site, conf_prefix, yearFrom, yearTo, interval, toShow)` | 取得元、会議名、対象年の範囲、集計間隔、グラフ表示の最低件数を設定します。指定した最終年も対象に含め、`./cache/<conf_prefix>/` を作成します。 |
| `parseAT.py` の `parseATlist(titles, authors).selectJP()` | 著者名を判定し、`(該当著者一覧, 対応タイトル一覧, 全著者延べ数, 該当著者延べ数, 全論文数, 該当著者を含む論文数)` を返します。該当著者が複数いる論文のタイトルは著者ごとに入ります。 |
| `parseATlist.makehist(authors, yr)` / `mergehist(histall, hist, yr)` | `{著者: {年: 出現回数}}` を作成し、年ごとの集計を加算します。グラフに渡す場合、年キーは `"2022"` のような文字列にします。 |
| `parseNAC.py` の `parseNAClist(names, links, affiliations, citations).selectJP(verbose=False)` | Google Scholar の一覧から該当者を抽出し、`(名前, リンク, 所属, 被引用数, 該当件数)` を返します。登録済みの姓名順の例外は `convertname()` と `convertgf()` で入れ替えます。 |
| `parseHist.py` の `parseHist(params, histall).plotsorted()` | 年ごとの欠損を 0 で補い、著者別の合計を降順で表示します。`toShow` 以上の著者をグラフ化し、`test.png` に保存します。 |
| `parseTitle.py` の `parseTitle(titles).wordfreq_bykw()` / `wordfreq_byword()` | 登録済みのキーワード・略語、またはスペース区切りの語を集計し、`(語, 頻度)` の一覧を降順で返します。両関数とも同じインスタンス内の集計に加算します。 |

### ローマ字氏名の判定（`jpnm.py`）

`jpnm().check(name, verbose=False)` は、名・姓の順に並んだ2語または3語の氏名を判定します。3語の場合は先頭を名、末尾を姓として扱います。ローマ字表記に基づく推定なので、個人の国籍や所属を確認する用途には適しません。

| 正規表現 | 用途 |
| --- | --- |
| `sjppat` / `snjpwpat` | `isJPlike(name, flg)` が、日本語のローマ字らしい綴りへの一致と、綴りの除外パターンへの一致を確認します。 |
| `snjpgpat` / `snjpfpat` | `isJPgiven(name)` と `isJPfamily(name)` が、名と姓をそれぞれ単体で判定します。 |
| `snjpname` | `isJPname(name)` がフルネームの除外を確認します。名や姓の単体で除外すると別人にも影響する場合に使います。 |

## English

confana is a Python package for extracting paper titles and authors from conference listings, counting publications by author and year, and measuring keyword frequency in titles. It can also retrieve researcher profiles from Google Scholar.

### Setup

```sh
python -m pip install requests beautifulsoup4 selenium matplotlib
python -m pip install openreview-py  # For OpenReview
```

Selenium methods use Microsoft Edge and load `./msedgedriver` from the working directory. `Gscholar()` also uses the Edge profile configured in the source. Set `OPENREVIEW_USERNAME` and `OPENREVIEW_PASSWORD` to supply OpenReview credentials. The parser prompts for missing values.

### Quick start

Run Python from the parent directory of `confana`. This example retrieves NeurIPS 2022 papers and counts matching author appearances and papers.

```python
from confana import parseATlist, parseUrl, set_param

site = "https://openreview.net/group?id=NeurIPS.cc/2022/Conference"
params = set_param(site, "NeurIPS", 2022, 2022, 1, 5)
parser = parseUrl(params, "2022")
ok, authors, titles, oral, spotlight, poster = parser.parseOpenReview(site)

if ok is True and titles:
    matching_authors, _, _, _, total, matching_papers = (
        parseATlist(titles, authors).selectJP()
    )
    print(f"Matching author appearances: {len(matching_authors)}")
    print(f"Papers with a matching author: {matching_papers}/{total}")
```

### Data retrieval (`parseUrl.py`)

`parseUrl(params, "2022")` appends the year to the conference prefix. Use `parseUrl(params)` when `params.conf_prefix` already includes the year, as in `ECCV2024`. Paper parsers return `(ok, authors_per_paper, titles)`. Parsers that track presentation types append oral, spotlight, and poster counts in that order. The status is `True` on success and either `False` or `-1` on failure, depending on the method.

| Method | Source and behavior |
| --- | --- |
| `parseCVF()` / `parseCVFsite(url)` | Read CVPR, ICCV, and other CVF Open Access listings. The first method follows the conference listing links. The second parses the supplied page. |
| `parsePapercept(url)` | Extract authors and titles from PaperCept programs such as odd-year ICRA and IROS. |
| `parseACL(url)` | Extract authors and titles from ACL Anthology listings such as ACL and EMNLP. |
| `parseOpenReview(url)` | Takes a group URL containing `?id=<venue ID>`. The NeurIPS 2021 and 2022 main conferences use API v1 `Blind_Submission`. Other venues use API v2 `Submission`. Detailed records are stored in `openreview_rows`. |
| `parseNeurIPS2026(url=...)` | Merge all official virtual tracks across Sydney, Atlanta, and Paris, deduplicate papers, and count presentation types. See `neurips2026_rows` for records, `neurips2026_sources` for sources, and `neurips2026_completeness` for coverage checks. |
| `parseECVA(url=...)` | Read the requested ECCV year from the ECVA paper listing. The parser returns six elements with zero presentation counts after parsing the listing. Retrieval or parsing errors return `(False, [], [])`. |
| `parseECVAnet(url)` | Read public JSON from an ECCV virtual site and count presentation types. Detailed records, including affiliations and ECVA identifiers, are stored in `eccvanet_rows`. |
| `parsePMLR(url, classifications=None)` | Parse a PMLR volume URL (`/v<volume>/`), such as a CoRL proceedings volume. Papers with unknown presentation types stay in the results and are counted in `pmlr_unknown_count`. Optional `classifications` maps paper URLs to a `category` (`oral` or `poster`) and a supporting `source_url`. |
| `Gscholar(maxpage)` | Read up to `maxpage` pages of the Google Scholar listing at `params.site`. Returns `(ok, names, profile_links, affiliations, citations)`. |
| `GscholarInd(names, nmlinks)` | Find the first listed publication whose leading author matches each profile name. Returns `(ok, {name: publication_citation_count})`. |
| `csvwrite(fname, *lists)` | Write the lists as columns in a UTF-8 CSV file. The shortest list determines the number of rows. |

For OpenReview API v1, accepted papers without a presentation type count as posters. API v2 can return `ok=True` with an empty result, so check the title list for the number of retrieved papers. The NeurIPS 2026 virtual-site parser returns a failure if any listed event is missing from the retrieved data.

`beautifulsoup(url)` fetches and parses HTML. `selenium()` and `selenium_sub(url, pt)` load pages and presentation tabs in a browser. `IEEERAS(url)` contains an IEEE Xplore parser and needs a fix to match the current `selenium()` signature before use.

### Configuration and analysis

| Module and method | Behavior and return value |
| --- | --- |
| `setParam.py` · `set_param(site, conf_prefix, yearFrom, yearTo, interval, toShow)` | Configure the source, conference prefix, inclusive year range, year interval, and minimum count for plotting. Creates `./cache/<conf_prefix>/`. |
| `parseAT.py` · `parseATlist(titles, authors).selectJP()` | Returns `(matching_authors, corresponding_titles, all_author_appearances, matching_author_appearances, all_papers, papers_with_a_match)`. A title appears once per matching author. |
| `parseATlist.makehist(authors, yr)` / `mergehist(histall, hist, yr)` | Build and combine `{author: {year: count}}` dictionaries. Use strings such as `"2022"` for year keys when plotting. |
| `parseNAC.py` · `parseNAClist(names, links, affiliations, citations).selectJP(verbose=False)` | Filter Google Scholar profiles by the name rules. Returns `(names, links, affiliations, citations, match_count)`. `convertname()` and `convertgf()` reorder names with registered surname-first exceptions. |
| `parseHist.py` · `parseHist(params, histall).plotsorted()` | Fill missing years with zero, print authors in descending order by total count, and plot authors meeting `toShow`. Saves the plot to `test.png`. |
| `parseTitle.py` · `parseTitle(titles).wordfreq_bykw()` / `wordfreq_byword()` | Count registered keywords and abbreviations or space-separated words. Both methods return `(term, count)` pairs in descending count order and add to the same instance histogram. |

### Romanized name matching (`jpnm.py`)

`jpnm().check(name, verbose=False)` evaluates two- or three-part names in given-name-first order. For three-part names, it treats the first part as the given name and the last as the family name. These rules estimate whether a spelling resembles a romanized Japanese name. They cannot establish nationality or affiliation.

| Pattern | Purpose |
| --- | --- |
| `sjppat` / `snjpwpat` | `isJPlike(name, flg)` checks whether the spelling follows the romanization pattern and whether it matches a spelling exclusion. |
| `snjpgpat` / `snjpfpat` | `isJPgiven(name)` and `isJPfamily(name)` check the given name and family name individually. |
| `snjpname` | `isJPname(name)` checks full-name exclusions. Use this list when excluding either name on its own would also affect other people. |
