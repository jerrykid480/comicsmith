"""Canonical application metadata contract for ComicInfo v2.0."""
from __future__ import annotations
from copy import deepcopy
from typing import Any

FORMAT_OPTIONS = ("Annual", "Anthology", "Crossover", "Director's Cut", "Graphic Novel", "Hard Cover", "Manga", "One-Shot", "Prestige", "Series", "Trade Paperback", "Webcomic")
PAGE_TYPES = ("FrontCover", "InnerCover", "Roundup", "Story", "Advertisement", "Editorial", "Letters", "Preview", "BackCover", "Other", "Deleted")
YES_NO = ("Unknown", "No", "Yes")
MANGA = ("Unknown", "No", "Yes", "YesAndRightToLeft")
AGE_RATINGS = ("Unknown", "Adults Only 18+", "Early Childhood", "Everyone", "Everyone 10+", "G", "Kids to Adults", "M", "MA15+", "Mature 17+", "PG", "R18+", "Rating Pending", "Teen", "X18+")

# id, label, XML tag, group, control, multiline, editable, bulk-editable
_ROWS = (
("series","Series","Series","Issue","text",False,True,True),("issue_number","Issue number","Number","Issue","text",False,True,True),("title","Issue title","Title","Issue","text",False,True,True),("volume","Volume","Volume","Issue","text",False,True,True),("count","Series issue count","Count","Issue","text",False,True,True),("publisher","Publisher","Publisher","Issue","text",False,True,True),("imprint","Imprint","Imprint","Issue","text",False,True,True),("year","Year","Year","Issue","text",False,True,True),("month","Month","Month","Issue","text",False,True,True),("day","Day","Day","Issue","text",False,True,True),("format","Format","Format","Issue","select",False,True,True),("language","Language (ISO)","LanguageISO","Issue","text",False,True,True),("age_rating","Age rating","AgeRating","Issue","select",False,True,True),("alternate_series","Alternate series","AlternateSeries","Issue","text",False,True,True),("alternate_number","Alternate number","AlternateNumber","Issue","text",False,True,True),("alternate_count","Alternate count","AlternateCount","Issue","text",False,True,True),
("writer","Writer","Writer","Credits","text",False,True,True),("penciller","Penciller","Penciller","Credits","text",False,True,True),("inker","Inker","Inker","Credits","text",False,True,True),("colorist","Colorist","Colorist","Credits","text",False,True,True),("letterer","Letterer","Letterer","Credits","text",False,True,True),("cover_artist","Cover artist","CoverArtist","Credits","text",False,True,True),("editor","Editor","Editor","Credits","text",False,True,True),
("summary","Summary","Summary","Story & Content","richtext",True,True,True),("genre","Genre","Genre","Story & Content","text",False,True,True),("characters","Characters","Characters","Story & Content","text",False,True,True),("teams","Teams","Teams","Story & Content","text",False,True,True),("locations","Locations","Locations","Story & Content","text",False,True,True),("story_arc","Story arc","StoryArc","Story & Content","text",False,True,True),("series_group","Series group","SeriesGroup","Story & Content","text",False,True,True),("main_character_or_team","Main character or team","MainCharacterOrTeam","Story & Content","text",False,True,True),("review","Review","Review","Story & Content","textarea",True,True,True),
("notes","Notes","Notes","Notes & Sources","textarea",True,True,True),("web","Web URL","Web","Notes & Sources","text",False,True,True),("community_rating","Community rating (0 to 5)","CommunityRating","Notes & Sources","text",False,True,True),
("black_and_white","Black and white","BlackAndWhite","Technical & Pages","select",False,True,True),("manga","Manga","Manga","Technical & Pages","select",False,True,True),("scan_information","Scan information","ScanInformation","Technical & Pages","textarea",True,True,True),
("page_count","Page count","PageCount","Technical & Pages","readonly",False,False,False),
)
FIELD_DEFINITIONS: dict[str,dict[str,Any]] = {}
for field,label,xml_tag,group,control,multiline,editable,bulk in _ROWS:
    item={"field":field,"label":label,"xml_tag":xml_tag,"group":group,"control":control,"multiline":multiline,"editable":editable,"bulk_editable":bulk}
    option_sets={"format":FORMAT_OPTIONS,"age_rating":AGE_RATINGS,"black_and_white":YES_NO,"manga":MANGA}
    if field in option_sets: item["options"]=list(option_sets[field])
    FIELD_DEFINITIONS[field]=item

# Recognized legacy/draft extensions are readable but never written as v2.0 fields.
# Recognized legacy/draft extensions are readable but never written as v2.0 fields.
READ_ONLY_EXTENSION_TAGS={"gtin":"GTIN","story_arc_number":"StoryArcNumber"}
for field,label,tag in (("gtin","GTIN","GTIN"),("story_arc_number","Story arc number","StoryArcNumber")):
    FIELD_DEFINITIONS[field]={"field":field,"label":label,"xml_tag":tag,"group":"Technical & Pages","control":"readonly","multiline":False,"editable":False,"bulk_editable":False,"read_only_extension":True}
for field,label,tag in (("gtin","GTIN","GTIN"),("story_arc_number","Story arc number","StoryArcNumber")):
    FIELD_DEFINITIONS[field]={"field":field,"label":label,"xml_tag":tag,"group":"Technical & Pages","control":"readonly","multiline":False,"editable":False,"bulk_editable":False,"read_only_extension":True}
NUMERIC_RULES={"count":{"kind":"integer"},"volume":{"kind":"integer"},"alternate_count":{"kind":"integer"},"year":{"kind":"integer"},"month":{"kind":"integer","minimum":1,"maximum":12},"day":{"kind":"integer","minimum":1,"maximum":31},"page_count":{"kind":"integer","minimum":0}}
ENUM_FIELDS={"black_and_white":YES_NO,"manga":MANGA,"age_rating":AGE_RATINGS}
DECIMAL_RULES={"community_rating":{"minimum":"0","maximum":"5","max_decimal_places":2}}
# Preserve ComicInfo v2.0 element order independently of UI grouping.
XML_FIELD_ORDER = (
    "title", "series", "issue_number", "count", "volume", "alternate_series",
    "alternate_number", "alternate_count", "summary", "notes", "year", "month",
    "day", "writer", "penciller", "inker", "colorist", "letterer", "cover_artist",
    "editor", "publisher", "imprint", "genre", "web", "page_count", "language",
    "format", "black_and_white", "manga", "characters", "teams", "locations",
    "scan_information", "story_arc", "series_group", "age_rating",
    "community_rating", "main_character_or_team", "review",
)
FIELD_TAGS={field:FIELD_DEFINITIONS[field]["xml_tag"] for field in XML_FIELD_ORDER}

def metadata_field_contract() -> dict[str,Any]:
    groups=[]
    for name in ("Issue","Credits","Story & Content","Notes & Sources","Technical & Pages"):
        fields=[deepcopy(item) for item in FIELD_DEFINITIONS.values() if item["group"]==name and item["editable"]]
        groups.append({"name":name,"bulk_title":"Technical" if name=="Technical & Pages" else name,"fields":fields})
    return {"schema_version":"2.0","fields":[deepcopy(x) for x in FIELD_DEFINITIONS.values()],"groups":groups,"page_types":list(PAGE_TYPES),"page_fields":[{"field":"image","type":"integer","minimum":0,"unique":True},{"field":"type","type":"enum","options":list(PAGE_TYPES)},{"field":"double_page","type":"boolean"},{"field":"bookmark","type":"string"},{"field":"key","type":"string"},{"field":"image_size","type":"integer"},{"field":"image_width","type":"integer"},{"field":"image_height","type":"integer"}],"options":{"format":list(FORMAT_OPTIONS),"age_rating":list(AGE_RATINGS),"black_and_white":list(YES_NO),"manga":list(MANGA)}}
