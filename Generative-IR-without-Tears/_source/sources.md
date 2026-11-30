# Evidence and teaching conventions

Prepared 2026-11-30. Original Chinese exposition, not a translation or official sequel to RL without Tears. No benchmark numbers are compared across papers. Citations on each page link to primary sources.

| Source | Inspected material | Supported use |
|---|---|---|
| GENRE, arXiv:2010.00904 | abstract and paper method | Entity-name generation, constrained candidate names |
| DSI, arXiv:2202.06991 | abstract and paper indexing/ID sections | doc→ID vs query→ID, identifier design |
| SEAL, arXiv:2204.10628 | abstract and paper method | Substring identifiers, text index and document mapping |
| NCI, arXiv:2206.02743 | abstract and paper method | Semantic IDs, prefix-aware decoding, query augmentation, consistency |
| TIGER, arXiv:2305.05065 | paper §3.1–3.2 | Learned residual-quantization-based codes, collision handling, sequence prediction |
| RIPOR, arXiv:2311.09134 | abstract and method overview | Relevance-driven IDs and prefix-oriented ranking; generic loss in lesson is NOT a reproduction of its exact objective |
| DSI++, arXiv:2212.09744v3 | abstract | Continual indexing and forgetting; no exact empirical improvement reproduced |
| LIGER, arXiv:2411.18814v2 | abstract | Controlled sequential retrieval comparison and hybrid proposal, explicitly small-scale benchmarks |
| DPR, arXiv:2004.04906 | abstract | Dual-encoder passage retrieval as representative baseline |
| RAG, arXiv:2005.11401 | abstract | Retrieval-augmented text generation, distinguished from generated retrieval identifiers |
| Stanford Introduction to Information Retrieval | official indexed book pages, evaluation sections | Basic indexing, retrieval and evaluation vocabulary |

Toy documents, all probabilities, scalar quantization codebooks, gradient example and metric examples are independently constructed. They illustrate mechanisms, not empirical effectiveness. Quantization does not simulate learned codebooks. Beam example has fixed depth 2 and deterministic lexical ties. Deleted IDs retain original scores without local renormalization. Python and JS use the same values. The Python example does not train a neural network or infer query semantics.

Review corrections: verified LIGER first author Yang (not Zhao); explicitly separate single-query RR from MRR; show original vs locally renormalized constrained scores; distinguish cold-start addressability, reachability and ranking quality; preserve no-JS static explanations. Browser and numerical validation records are maintained with the delivery report.
