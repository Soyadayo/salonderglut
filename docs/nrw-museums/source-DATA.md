# データ仕様

元CSVは UTF-8（BOM許容）、132行、16列。空欄はnull。全列を raw_source に保持する。

| CSV列 | 正規化先 |
|---|---|
| 美術館名 | name |
| 都市 | city |
| 行政管区 | region |
| 種別 | source_type |
| 主な内容 | description_ja |
| RuhrKunstMuseen | ruhr_member（○のみtrue、空欄はnull） |
| 備考 | notes_ja |
| 公式サイト | website_url |
| URL確認 | website_check |
| 住所 | address |
| 住所確認 | address_check |
| Googleマップ | maps_url |
| Wikipedia(独語) | wikipedia_url |
| Wikipedia確認 | wikipedia_check |
| 今回の確認根拠 | verification_evidence |
| 今回の確認状況 | verification_status |

IDは初回取り込み時に nrw-0001〜nrw-0132 を付与し固定する。今後は既存IDを持つ管理用データを更新し、行順から再採番しない。重複候補は報告のみ、自動統合しない。K20とK21などは別会場として保持。

追加項目は facility_type, genres, latitude, longitude, coordinate_status, coordinate_source, coordinate_checked_at, description_de, description_en, operating_status, updated_at。初期値は未分類・空配列・null・unknown。座標はWGS84、緯度経度の両方を必要とし、確認済みのみ地図表示。Google Maps検索URLから座標を推測しない。

施設形態の候補 museum, kunstverein, kunsthalle, off_space, artist_house, private_collection, sculpture_park, other, unknown。元種別の美術館・現代美術館・大学美術館→museum、美術協会→kunstverein、作家館→artist_house、彫刻公園→sculpture_park。展示館・私設・工芸・宗教美術等は個別確認までunknown。これは暫定分類であり原文は保持する。

ジャンル候補 contemporary, modern, historical, painting, sculpture, photography, media, craft_ceramics, design, religious, non_european, ancient。複数可。現代美術館→contemporary、工芸→craft_ceramics、宗教美術→religious、彫刻・彫刻公園→sculpture、デザイン→design、古代美術→ancient、アジア美術・民族美術→non_european を暫定タグとする。他は人が確認する。

現状の欠損：住所3、公式URL2、Wikipedia16、今回未検証106、座標132。Ruhr加盟の明示22。空欄を非加盟と断定しない。確認状況の原文を保持し、施設全体が検証済みと誤認させない。

更新時はIDの一意性、必須値、URL形式、座標範囲、件数差分を検証。欠損は警告、重複ID・不正座標・必須値欠損はビルド失敗。原文と補正値の変更履歴をGitで管理。外部情報の取得・翻訳は別作業とし、根拠と確認日を保存する。
