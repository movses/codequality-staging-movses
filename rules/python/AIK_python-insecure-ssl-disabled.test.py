import aiohttp

import time
import datetime
import requests
import json
import lxml
from bs4 import BeautifulSoup
import csv
import asyncio

async def request_access(self, access_point: AccessPoint, badge_number: str, count: int, timeout: int = 5) -> ApiResponse:
        """
        Requests access to an access point for a visitor with a badge number.
        :param access_point: The access point where access is requested.
        :param badge_number: The badge number of the visitor.
        :param count: The number of visitors requesting access, typically 1 but can be more for monitors.
        :param timeout: The timeout in seconds for the HTTP request.
        :return: An ApiResponse object that contains the result of the request.
        :rtype: ApiResponse
        """

        request = {"badgeNumber": badge_number, "instant": self.__get_instant(), "count": 1}

        try:
            async with aiohttp.ClientSession() as session:
                async with session.post(f"{self.__api_url}{access_point.name}/access"
                                        , headers=self.__get_http_headers()
                                        , json=request
                                        ,
# ruleid:    AIK_python-insecure-ssl-disabled                    
                                        ssl = False
                                        , timeout=ClientTimeout(total=timeout, sock_connect=30)) as response:
                    return ApiResponse.from_dict(response.status, await response.json())

        except Exception as e:
            self.__logger.error(f'Error occurred: {e}')
            self.__logger.debug("Stack trace:", exc_info=True)
            return ApiResponse.from_unexpected_error(e)


async def gether_data():
    headers = {
        'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/98.0.4758.82 Safari/537.36',
        'accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.9',
    }

    url = 'https://www.labirint.ru/genres/2308/?display=table'

    async with aiohttp.ClientSession() as session:
# ok: AIK_python-insecure-ssl-disabled
        response = await session.get(url=url, headers=headers)
        soup = BeautifulSoup(await response.text(), 'lxml')
        page_count = int(soup.find('div', 'pagination-number').find_all('a')[-1].text)
        tasks = []
        for page in range(1, page_count + 1):
            task = asyncio.create_task(get_page_data(session, page))
            tasks.append(task)
        await asyncio.gather(*tasks)


class API:
    async def _request(
        self,
        url: str,
        method: str = "GET",
        params: Optional[Dict] = None,
        data: Optional[Dict] = None,
        headers: Optional[Dict] = None,
    ) -> Union[Dict, List[Union[Dict, int]]]:
        async with aiohttp.ClientSession() as session:
            try:
# ok: AIK_python-insecure-ssl-disabled
                async with session.request(
                    method, url, params=params, data=data, headers=headers
                ) as response:
                    if response.status == 200:
                        answer = await response.json()

                        if "status_code" in answer:
                            return [{"detail": answer["detail"]}, answer["status_code"]]

                        return answer if isinstance(answer, dict) else {"data": answer}

                    return [{"detail": await response.text()}, response.status]

            except ClientConnectorError:
                return [{"detail": "Connection error"}, 500]

            except Exception as e:
                return [{"detail": f"Unknown error: {e}"}, 500]