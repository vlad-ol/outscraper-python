from typing import Iterator, Optional, TYPE_CHECKING

from outscraper.shema.businesses import BusinessFilters, BusinessSearchResult, Business

if TYPE_CHECKING:
    from outscraper import OutscraperClient


class BusinessesAPI:
    def __init__(self, client: 'OutscraperClient') -> None:
        self._client = client

    def search(self, business_filters: Optional[BusinessFilters] = None, limit: int = 100, cursor: Optional[str] = None) -> 'BusinessSearchResult':
        '''
            Search business locations with optional enrichment.

            Parameters:
                    business_filters (BusinessFilters): Filters to apply to the search.
                    limit (int): Maximum number of results to return.
                    cursor (str): Cursor for pagination.

            Returns:
                    BusinessSearchResult: The search results including items, next cursor, and total estimated count.
        '''
        '''
            Fetch user UI tasks.

                    Parameters:
                            query (str): parameter specifies the search query (tag).
                            last_id (str): parameter specifies the last task ID. It's commonly used in pagination.
                            page_size (int): parameter specifies the number of items to return.

                    Returns:
                            tuple[list, bool]: (tasks, has_more)

            See: https://app.outscraper.com/api-docs
        '''

        paylaod = {'limit': limit, 'cursor': cursor, 'filters': business_filters.to_payload() if business_filters else {}}
        data = self._client._request('POST', '/businesses', json=paylaod).json()
        return BusinessSearchResult(
            items=[Business.from_dict(i) for i in data['items']],
            next_cursor=data.get('next_cursor'),
            total_estimated=data.get('total_estimated'),
        )

    def iter_search(self, **kwargs) -> Iterator[Business]:
        '''
            Generator that auto-paginates over search results.

            Parameters:
                    business_filters (BusinessFilters): Filters to apply to the search.
                    limit (int): Maximum number of results to return.
                    cursor (str): Cursor for pagination.

            Yields:
                    Business: Each business item from the search results.

            See: https://app.outscraper.com/api-docs
        '''
        cursor = None

        while True:
            page = self.search(cursor=cursor, **kwargs)

            for item in page.items:
                yield item
            if not page.next_cursor:
                break
            cursor = page.next_cursor

    def get(self, os_id: str = None, place_id: str = None, google_id: str = None) -> Optional[Business]:
        '''
            Get detailed information about a specific business by Outscraper ID, Google Place ID, or Google Business ID.

            Parameters:
                    os_id (str): Outscraper business ID.
                    place_id (str): Google Place ID.
                    google_id (str): Google Business ID.
        '''

        paylaod = {}
        business_id = None # TODO

        if os_id:
            paylaod['os_id'] = os_id
        elif place_id:
            paylaod['place_id'] = place_id
        elif google_id:
            paylaod['google_id'] = google_id
        else:
            raise ValueError('One of os_id, place_id, or google_id must be provided.')

        data = self._client._request('GET', f'/businesses/{business_id}')
        return Business.from_dict(data) if data else None
