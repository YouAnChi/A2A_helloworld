import asyncio
import httpx
from typing import Any
from uuid import uuid4
from a2a.client import A2ACardResolver, A2AClient
from a2a.types import MessageSendParams, SendMessageRequest


async def main() -> None:
    async with httpx.AsyncClient() as httpx_client:
        resolver = A2ACardResolver(httpx_client=httpx_client, base_url='http://localhost:9999')
        agent_card = await resolver.get_agent_card(relative_card_path='/.well-known/agent.json')
        client = A2AClient(httpx_client=httpx_client, agent_card=agent_card)
        send_message_payload: dict[str, Any] = {
            'message': {
                'role': 'user',
                'parts': [{'type': 'text', 'text': 'hi'}],
                'messageId': uuid4().hex,
            },
        }
        request = SendMessageRequest(
            id=uuid4().hex,
            params=MessageSendParams(**send_message_payload)
        )
        response = await client.send_message(request)
        print(response.model_dump(mode='json', exclude_none=True))


if __name__ == '__main__':
    asyncio.run(main())
