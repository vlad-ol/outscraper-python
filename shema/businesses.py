from dataclasses import dataclass, field
from typing import List, Optional, Any, Dict

from .common import SearchResultPage


@dataclass
class BusinessFilters:
    # IDENTIFIERS
    os_ids: List[str] = field(default_factory=list)          # internal Outscraper IDs
    place_ids: List[str] = field(default_factory=list)       # Google place_ids
    google_ids: List[str] = field(default_factory=list)      # Google business IDs
    domains: List[str] = field(default_factory=list)         # company website domains
    name: Optional[str] = None

    # CATEGORY / TYPES
    types: List[str] = field(default_factory=list)
    # ignore_types: List[str] = field(default_factory=list)
    # prices: List[str] = field(default_factory=list)
    rating: Optional[str] = None
    reviews: Optional[str] = None
    # business_status: Optional[str] = None

    # CONTACT
    number: Optional[str] = None
    unique_phone: Optional[bool] = None
    mobile: Optional[bool] = None
    email_and_phone: Optional[str] = None
    contact_categories: List[str] = field(default_factory=list)
    unique_domain: Optional[bool] = None

    # LOCATION
    country_code: Optional[str] = None
    states: List[str] = field(default_factory=list)
    cities: List[str] = field(default_factory=list)
    counties: List[str] = field(default_factory=list)
    postal_codes: List[str] = field(default_factory=list)
    geo_filters: List[Any] = field(default_factory=list) # TODO

    # META / TIME
    added_from: Optional[int] = None
    added_to: Optional[int] = None
    located_os_id: Optional[str] = None
    area_service: Optional[bool] = None
    verified: Optional[bool] = None

    def to_payload(self) -> Dict[str, Any]:
        data = self.__dict__.copy()
        return {k: v for k, v in data.items() if v not in (None, [], {}, '')}

    @classmethod
    def from_place_ids(cls, place_ids: List[str]) -> 'BusinessFilters':
        return cls(place_ids=place_ids)

    @classmethod
    def from_place_id(cls, place_id: str) -> 'BusinessFilters':
        return cls(place_ids=[place_id])

    @classmethod
    def from_domains(cls, domains: List[str]) -> 'BusinessFilters':
        return cls(domains=domains)

    @classmethod
    def from_domain(cls, domain: str) -> 'BusinessFilters':
        return cls(domains=[domain])


@dataclass
class BusinessSearchResult(SearchResultPage):
    items: List['Business']


@dataclass
class Business:
    display_name: str
    types: list = None
    type: str = None

    country_code: str = None
    state: str = None
    city: str = None
    county: str = None
    street: str = None
    postal_code: str = None
    address: str = None
    latitude: str = None
    longitude: str = None

    phone: str = None
    phone_type: str = None

    email_1: str = None
    email_1_title: str = None
    email_1_first_name: str = None
    email_1_last_name: str = None
    email_2: str = None
    email_2_title: str = None
    email_2_first_name: str = None
    email_2_last_name: str = None
    email_3: str = None
    email_3_title: str = None
    email_3_first_name: str = None
    email_3_last_name: str = None

    linkedin: str = None
    facebook: str = None
    twitter: str = None
    instagram: str = None
    tiktok: str = None
    whatsapp: str = None
    youtube: str = None
    site: str = None
    site_generator: str = None

    photo: str = None
    photos_count: int = None
    rating: float = None
    rating_history: list = None
    reviews: int = None
    reviews_link: str = None
    range: str = None
    business_status: str = None
    business_status_history: list = None
    booking_appointment_link: str = None
    menu_link: str = None
    verified: bool = None
    owner_title: str = None
    located_in: str = None
    os_id: str = None
    google_id: str = None
    place_id: str = None
    cid: str = None
    gmb_link: str = None
    located_os_id: str = None
    working_hours: object = None
    area_service: bool = None
    about: str = None

    corp_name: str = None
    corp_employees: str = None
    corp_revenue: str = None
    corp_founded_year: str = None
    corp_is_public: bool = None

    added_at: str = None
    updated_at: str = None
