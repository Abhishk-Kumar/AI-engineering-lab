# from langchain_retrievers import BM25Retriever
# from dotenv import load_dotenv
# from langchain_huggingface import HuggingFaceEmbeddings
# from langchain_chroma import Chroma
# from langchain_core.documents import Document
# from langchain_classic.retrievers import EnsembleRetriever



# load_dotenv()
# embedding_model = HuggingFaceEmbeddings(
#     model_name="sentence-transformers/all-MiniLM-L6-v2"
# )


# docs = [
#     Document(
#         page_content="The iPhone 16 Pro Max (IP16PM-256-TI) features an A18 Pro chip, "
#                      "256GB storage, a 6.9-inch display, and a 4685 mAh battery.",
#         metadata={"id": "DOC001", "category": "smartphone", "product_code": "IP16PM-256-TI"}
#     ),

#     Document(
#         page_content="The Samsung Galaxy S24 FE, product code SAM-S24FE-128-GR, "
#                      "uses the Exynos 2400e processor and supports 5G, NFC, and Wi-Fi 6E.",
#         metadata={"id": "DOC002", "category": "smartphone", "product_code": "SAM-S24FE-128-GR"}
#     ),

#     Document(
#         page_content="The Dell XPS 13 laptop (DXPS13-9340-I7) has an Intel Core Ultra 7 CPU, "
#                      "16GB LPDDR5x RAM, a 512GB NVMe SSD, and Thunderbolt 4 ports.",
#         metadata={"id": "DOC003", "category": "laptop", "product_code": "DXPS13-9340-I7"}
#     ),

#     Document(
#         page_content="The Logitech MX Master 3S wireless mouse (LOG-MXM3S-GR) supports "
#                      "Bluetooth Low Energy (BLE), USB-C charging, and 8000 DPI tracking.",
#         metadata={"id": "DOC004", "category": "accessory", "product_code": "LOG-MXM3S-GR"}
#     ),

#     Document(
#         page_content="The TP-Link Archer AX55 (TPL-AX55-V1) is a dual-band Wi-Fi 6 router "
#                      "supporting 802.11ax, OFDMA, MU-MIMO, WPA3 security, and speeds up to AX3000.",
#         metadata={"id": "DOC005", "category": "networking", "product_code": "TPL-AX55-V1"}
#     ),

#     Document(
#         page_content="The NVIDIA GeForce RTX 4070 Super (GPU-RTX4070S-12G) includes "
#                      "12GB GDDR6X VRAM, DLSS 3, ray tracing, and CUDA acceleration for AI workloads.",
#         metadata={"id": "DOC006", "category": "gpu", "product_code": "GPU-RTX4070S-12G"}
#     ),

#     Document(
#         page_content="The Kingston NV2 SSD (KNG-NV2-1TB) is a 1TB M.2 2280 NVMe PCIe 4.0 "
#                      "solid-state drive. SSD means Solid-State Drive, and NVMe means Non-Volatile Memory Express.",
#         metadata={"id": "DOC007", "category": "storage", "product_code": "KNG-NV2-1TB"}
#     ),

#     Document(
#         page_content="The HP LaserJet Pro MFP M428fdw (HP-LJ-M428FDW) is a monochrome "
#                      "multifunction printer supporting ADF, A4 printing, duplex printing, "
#                      "and OCR (Optical Character Recognition).",
#         metadata={"id": "DOC008", "category": "printer", "product_code": "HP-LJ-M428FDW"}
#     ),

#     Document(
#         page_content="The Cisco Catalyst 9200L switch (CISCO-C9200L-24T-4G) provides "
#                      "24 Gigabit Ethernet ports and 4 SFP uplink ports. VLAN means Virtual LAN, "
#                      "and PoE means Power over Ethernet.",
#         metadata={"id": "DOC009", "category": "networking", "product_code": "CISCO-C9200L-24T-4G"}
#     ),

#     Document(
#         page_content="The AMD Ryzen 7 7800X3D CPU (AMD-R7-7800X3D) has 8 cores, 16 threads, "
#                      "and 3D V-Cache technology. TDP means Thermal Design Power.",
#         metadata={"id": "DOC010", "category": "processor", "product_code": "AMD-R7-7800X3D"}
#     ),

   
# ]

# def hybrid_search():
#     # sample docs 
#     vectorstore=Chroma.from_documents(docs, embedding_model, collection_name="tech_products")
#     # fetch top 3 results by vector_retriever
    
#     vector_retriever=vectorstore.as_retriever(search_type="similarity", search_kwargs={"k":3 }) 
#     print("vector retriever ready")
#     bm25_retriever=BM25Retriever.from_documents(docs, k=3) # fetches top3 by keyword matching
#     # combine both results 
#     ensemble_retriever=EnsembleRetriever(retrievers=[bm25_retriever, vector_retriever], weights=[0.5, 0.5])

#     # test hybrid search 
#     test_query_result=ensemble_retriever.invoke("RTX4070S-12G GPU specifications")
#     print(test_query_result)

# for doc in results:
#     print(doc.metadata, doc.page_content)



from dotenv import load_dotenv
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_chroma import Chroma
from langchain_core.documents import Document
from langchain_community.retrievers import BM25Retriever
from langchain_classic.retrievers import EnsembleRetriever

load_dotenv()

# 1. Embedding model for semantic search
embedding_model = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

# 2. Sample product documents
docs = [
    Document(
        page_content="The iPhone 16 Pro Max (IP16PM-256-TI) features an A18 Pro chip, 256GB storage, a 6.9-inch display, and a 4685 mAh battery.",
        metadata={"id": "DOC001", "category": "smartphone", "product_code": "IP16PM-256-TI"}
    ),
    Document(
        page_content="The Samsung Galaxy S24 FE, product code SAM-S24FE-128-GR, uses the Exynos 2400e processor and supports 5G, NFC, and Wi-Fi 6E.",
        metadata={"id": "DOC002", "category": "smartphone", "product_code": "SAM-S24FE-128-GR"}
    ),
    Document(
        page_content="The Dell XPS 13 laptop (DXPS13-9340-I7) has an Intel Core Ultra 7 CPU, 16GB LPDDR5x RAM, a 512GB NVMe SSD, and Thunderbolt 4 ports.",
        metadata={"id": "DOC003", "category": "laptop", "product_code": "DXPS13-9340-I7"}
    ),
    Document(
        page_content="The Logitech MX Master 3S wireless mouse (LOG-MXM3S-GR) supports Bluetooth Low Energy (BLE), USB-C charging, and 8000 DPI tracking.",
        metadata={"id": "DOC004", "category": "accessory", "product_code": "LOG-MXM3S-GR"}
    ),
    Document(
        page_content="The TP-Link Archer AX55 (TPL-AX55-V1) is a dual-band Wi-Fi 6 router supporting 802.11ax, OFDMA, MU-MIMO, WPA3 security, and speeds up to AX3000.",
        metadata={"id": "DOC005", "category": "networking", "product_code": "TPL-AX55-V1"}
    ),
    Document(
        page_content="The NVIDIA GeForce RTX 4070 Super (GPU-RTX4070S-12G) includes 12GB GDDR6X VRAM, DLSS 3, ray tracing, and CUDA acceleration for AI workloads.",
        metadata={"id": "DOC006", "category": "gpu", "product_code": "GPU-RTX4070S-12G"}
    ),
    Document(
        page_content="The Kingston NV2 SSD (KNG-NV2-1TB) is a 1TB M.2 2280 NVMe PCIe 4.0 solid-state drive. SSD means Solid-State Drive, and NVMe means Non-Volatile Memory Express.",
        metadata={"id": "DOC007", "category": "storage", "product_code": "KNG-NV2-1TB"}
    ),
    Document(
        page_content="The HP LaserJet Pro MFP M428fdw (HP-LJ-M428FDW) is a monochrome multifunction printer supporting ADF, A4 printing, duplex printing, and OCR (Optical Character Recognition).",
        metadata={"id": "DOC008", "category": "printer", "product_code": "HP-LJ-M428FDW"}
    ),
    Document(
        page_content="The Cisco Catalyst 9200L switch (CISCO-C9200L-24T-4G) provides 24 Gigabit Ethernet ports and 4 SFP uplink ports. VLAN means Virtual LAN, and PoE means Power over Ethernet.",
        metadata={"id": "DOC009", "category": "networking", "product_code": "CISCO-C9200L-24T-4G"}
    ),
    Document(
        page_content="The AMD Ryzen 7 7800X3D CPU (AMD-R7-7800X3D) has 8 cores, 16 threads, and 3D V-Cache technology. TDP means Thermal Design Power.",
        metadata={"id": "DOC010", "category": "processor", "product_code": "AMD-R7-7800X3D"}
    ),
]


def print_results(title, results, source_sets=None):
    print("\n" + "=" * 75)
    print(title)
    print("=" * 75)

    if not results:
        print("No documents found.")
        return

    for rank, doc in enumerate(results, start=1):
        metadata = doc.metadata
        doc_id = metadata.get("id", "Unknown")
        code = metadata.get("product_code", "N/A")
        category = metadata.get("category", "N/A")

        print(f"\nRank: {rank}")
        print(f"Document ID : {doc_id}")
        print(f"Product Code: {code}")
        print(f"Category    : {category}")

        if source_sets is not None:
            vector_ids, bm25_ids = source_sets

            in_vector = doc_id in vector_ids
            in_bm25 = doc_id in bm25_ids

            if in_vector and in_bm25:
                source = "VECTOR + BM25"
            elif in_vector:
                source = "VECTOR ONLY"
            elif in_bm25:
                source = "BM25 ONLY"
            else:
                source = "CHECK SOURCE"

            print(f"Retrieved by: {source}")

        print(f"Content     : {doc.page_content}")


def hybrid_search():
    query = "RTX4070S-12G GPU specifications"

    print("\n" + "#" * 75)
    print("HYBRID SEARCH DEMO")
    print(f"Query: {query}")
    print("#" * 75)

    # 3. Create Chroma vector store
    vector_store = Chroma.from_documents(
        documents=docs,
        embedding=embedding_model,
        collection_name="tech_products_hybrid_demo",
    )

    # 4. Vector retriever: top 3 semantic matches
    vector_retriever = vector_store.as_retriever(
        search_type="similarity",
        search_kwargs={"k": 3},
    )

    vector_results = vector_retriever.invoke(query)

    print_results(
        "1. VECTOR SEARCH — TOP 3",
        vector_results,
    )

    # 5. BM25 retriever: top 3 keyword matches
    bm25_retriever = BM25Retriever.from_documents(
        docs,
        k=3,
    )

    bm25_results = bm25_retriever.invoke(query)

    print_results(
        "2. BM25 KEYWORD SEARCH — TOP 3",
        bm25_results,
    )

    # Track which retriever returned each document
    vector_ids = {doc.metadata["id"] for doc in vector_results}
    bm25_ids = {doc.metadata["id"] for doc in bm25_results}

    # 6. Combine both retrievers
    ensemble_retriever = EnsembleRetriever(
        retrievers=[
            bm25_retriever,
            vector_retriever,
        ],
        weights=[0.5, 0.5],
    )

    ensemble_results = ensemble_retriever.invoke(query)

    print_results(
        "3. ENSEMBLE HYBRID SEARCH — COMBINED RESULTS",
        ensemble_results,
        source_sets=(vector_ids, bm25_ids),
    )

    # 7. Summary of overlap
    print("\n" + "=" * 75)
    print("4. RETRIEVAL COMPARISON")
    print("=" * 75)
    print(f"Vector results : {sorted(vector_ids)}")
    print(f"BM25 results   : {sorted(bm25_ids)}")
    print(f"Common results : {sorted(vector_ids & bm25_ids)}")
    print(f"Vector only    : {sorted(vector_ids - bm25_ids)}")
    print(f"BM25 only      : {sorted(bm25_ids - vector_ids)}")
    print(f"Hybrid count   : {len(ensemble_results)} unique results")


if __name__ == "__main__":
    hybrid_search()
