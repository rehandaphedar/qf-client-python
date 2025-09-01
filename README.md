# Introduction

A python API client for the [Quran Foundation API](https://api-docs.quran.foundation/).

# Installation

```sh
pip install git+https://git.sr.ht/~rehandaphedar/qf-client-python
```

# Usage

The recommended way to authenticate is using `httpx-auth`.
It manages the token automatically.
First, install it by running:

```sh
pip install httpx-auth
```

Then, use it like so:

```python
import httpx_auth

from qf_client_python.content import Client
from qf_client_python.content.api.chapters import chapter

# Assign these
client_id: str
client_secret: str

base_url = "https://apis.quran.foundation/content/api/v4"
token_url = "https://oauth2.quran.foundation/oauth2/token"
scope = "content"

oauth2 = httpx_auth.OAuth2ClientCredentials(
    token_url=token_url,
    client_id=client_id,
    client_secret=client_secret,
    scope=scope,
    header_name="x-auth-token",
    header_value="{token}",
)

client = Client(
    base_url, headers={"x-client-id": client_id}, httpx_args={"auth": oauth2}
)

# Now make any request you want using the client
print(chapter.sync(1, client=client))
```

You can also just use the types from the `content` package, for example, for unmarshaling API responses in a case where they are cached as local JSON files.

# Generation

```sh
./generate.sh
```

# Considerations

- For now, the schemas are slightly different from the ones in the [official repo](https://github.com/quran/qf-api-docs) - Mainly with regards to `operationId`s. Based off of [my PR](https://github.com/quran/qf-api-docs/pull/16).

- Some schemas are incomplete, so you might have to manually unmarshal some responses.
