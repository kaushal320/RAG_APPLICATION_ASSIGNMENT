from app.schemas import ChunkStrategy


def fixed_chunks(text: str, size: int = 800, overlap: int = 100) -> list[str]:
    """Split into fixed-size character windows that overlap."""
    return [text[i : i + size] for i in range(0, len(text), size - overlap)]


def recursive_chunks(
    text: str, size: int = 500, separators: tuple[str, ...] = ("\n\n", "\n", ". ", " ")
) -> list[str]:
    """Split on the largest separator first, recursing only into oversized pieces."""
    if len(text) <= size:
        return [text]
    if not separators:
        return [text[i : i + size] for i in range(0, len(text), size)]
    separator, rest = separators[0], separators[1:]
    parts = text.split(separator)
    pieces = [part + separator for part in parts[:-1]] + parts[-1:]
    chunks: list[str] = []
    current = ""
    for piece in pieces:
        if len(current) + len(piece) <= size:
            current += piece
            continue
        if current:
            chunks.append(current)
        current = ""
        if len(piece) <= size:
            current = piece
        else:
            chunks.extend(recursive_chunks(piece, size, rest))
    return chunks + [current] if current else chunks


def chunk_text(text: str, strategy: ChunkStrategy) -> list[str]:
    splitter = fixed_chunks if strategy is ChunkStrategy.FIXED else recursive_chunks
    return [c.strip() for c in splitter(text) if c.strip()]