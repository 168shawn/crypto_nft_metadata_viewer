# NFT 元數據查看器 (Python)

這是一個使用 Python 建立的工具，用於獲取指定 NFT 的元數據。它利用 OpenSea API 來查詢 NFT 的詳細信息，包括名稱、描述、圖片 URL、屬性等。

## 功能

- 根據 NFT 合約地址和 Token ID 獲取 NFT 的元數據。
- 以 JSON 格式顯示獲取的元數據。

## 安裝與運行

1.  **克隆倉庫**：
    ```bash
    git clone https://github.com/168shawn/crypto_nft_metadata_viewer.git
    cd crypto_nft_metadata_viewer
    ```

2.  **安裝依賴**：
    ```bash
    pip install -r requirements.txt
    ```

3.  **運行程式**：
    ```bash
    python main.py
    ```

## 使用方法

運行程式後，您將被提示輸入 NFT 的合約地址和 Token ID。程式將向 OpenSea API 發送請求，並顯示返回的元數據。

### 範例

```
NFT 元數據查看器
-----------------------
請輸入 NFT 合約地址 (例如: 0xbc4ca0eda7647a8ab7c2061c2e118a18a936f13d) 或輸入 'exit' 退出: 0xbc4ca0eda7647a8ab7c2061c2e118a18a936f13d
請輸入 NFT Token ID (例如: 1): 1
正在獲取合約地址 0xbc4ca0eda7647a8ab7c2061c2e118a18a936f13d, Token ID 1 的元數據...

--- NFT 元數據 ---
{
    "nft": {
        "identifier": "1",
        "collection": "boredapeyachtclub",
        "contract": "0xbc4ca0eda7647a8ab7c2061c2e118a18a936f13d",
        "token_standard": "erc721",
        "name": "Bored Ape Yacht Club #1",
        "description": "The Bored Ape Yacht Club is a collection of 10,000 unique Bored Ape NFTs— unique digital collectibles living on the Ethereum blockchain. Your Bored Ape doubles as your Yacht Club membership card, and grants access to members-only benefits: the bathroom wall, a collaborative graffiti board, and access to THE YACHT CLUB. Future areas and perks can be unlocked by the community through roadmap activation. Visit www.BoredApeYachtClub.com for more details.",
        "image_url": "https://i.seadn.io/gcs/files/02123e20037303023030303030303030.png",
        "metadata_url": "https://opensea.io/assets/ethereum/0xbc4ca0eda7647a8ab7c2061c2e118a18a936f13d/1",
        "created_at": "2021-04-23T18:00:00Z",
        "updated_at": "2023-09-28T00:00:00Z",
        "is_disabled": false,
        "is_nsfw": false,
        "animation_url": null,
        "cached_animation_url": null,
        "cached_image_url": "https://i.seadn.io/gcs/files/02123e20037303023030303030303030.png",
        "creator": "0x...",
        "traits": [
            {
                "trait_type": "Background",
                "value": "Orange",
                "display_type": null,
                "max_value": null,
                "order": null
            },
            {
                "trait_type": "Mouth",
                "value": "Bored Unshaven",
                "display_type": null,
                "max_value": null,
                "order": null
            }
        ]
    }
}
-------------------

請輸入 NFT 合約地址 (例如: 0xbc4ca0eda7647a8ab7c2061c2e118a18a936f13d) 或輸入 'exit' 退出: exit
```

請注意，實際的元數據內容會因 NFT 而異。為了避免頻繁的 API 請求，您可能需要申請 OpenSea API Key。
