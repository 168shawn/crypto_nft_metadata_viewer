import requests
import json

def get_nft_metadata(contract_address, token_id):
    # OpenSea API endpoint for a single NFT
    # Note: OpenSea API v1 is deprecated, using v2 for specific NFT lookup
    # This requires an API key for production use, but for simple queries, it might work without one for public data.
    # For robust use, consider signing up for an OpenSea API key.
    url = f"https://api.opensea.io/api/v2/chain/ethereum/contract/{contract_address}/nfts/{token_id}"
    
    headers = {
        "Accept": "application/json"
        # "X-API-KEY": "YOUR_OPENSEA_API_KEY" # Uncomment and add your API key if you encounter rate limits or need more robust access
    }

    try:
        response = requests.get(url, headers=headers)
        response.raise_for_status()  # Raise an exception for HTTP errors
        metadata = response.json()
        return metadata
    except requests.exceptions.RequestException as e:
        print(f"Error fetching NFT metadata: {e}")
        return None

def main():
    print("NFT 元數據查看器")
    print("-----------------------")

    while True:
        contract_address = input("請輸入 NFT 合約地址 (例如: 0xbc4ca0eda7647a8ab7c2061c2e118a18a936f13d) 或輸入 'exit' 退出: ").strip()
        if contract_address.lower() == 'exit':
            break

        token_id = input("請輸入 NFT Token ID (例如: 1): ").strip()
        
        if not contract_address or not token_id:
            print("合約地址和 Token ID 不能為空。請重新輸入。\n")
            continue

        print(f"正在獲取合約地址 {contract_address}, Token ID {token_id} 的元數據...")
        metadata = get_nft_metadata(contract_address, token_id)

        if metadata:
            print("\n--- NFT 元數據 --- ")
            print(json.dumps(metadata, indent=4, ensure_ascii=False))
            print("-------------------\n")
        else:
            print("無法獲取 NFT 元數據。請檢查合約地址和 Token ID 是否正確，或稍後再試。\n")

if __name__ == "__main__":
    main()

