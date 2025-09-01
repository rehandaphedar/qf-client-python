#!/usr/bin/env sh

redocly bundle schemas/content-apis/v4.json --dereferenced --output schemas/content-apis/v4-bundled.json
redocly bundle schemas/oauth2-apis/v1.json --dereferenced --output schemas/oauth2-apis/v1-bundled.json
redocly bundle schemas/user-apis/v1.json --dereferenced --output schemas/user-apis/v1-bundled.json

openapi-python-client generate --path schemas/content-apis/v4-bundled.json --output-path qf_client_python/content --overwrite --config <(echo "package_name_override: content") --meta none
openapi-python-client generate --path schemas/oauth2-apis/v1-bundled.json --output-path qf_client_python/oauth2 --overwrite --config <(echo "package_name_override: oauth2") --meta none
openapi-python-client generate --path schemas/user-apis/v1-bundled.json --output-path qf_client_python/user --overwrite --config <(echo "package_name_override: user") --meta none
