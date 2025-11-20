# NOTE: This file has been automatically generated, do not modify!
from typing import Annotated, Optional, TypedDict, List
from pydantic import Field

class Function(TypedDict):
    start_address: int
    end_address: int
    name: str
    prototype: str

class Entrypoint(TypedDict):
    address: int
    name: str
    ordinal: int

class Block(TypedDict):
    start_address: int
    end_address: int
    type: str
    successor_addresses: List[int]

class CFGNode(TypedDict):
    id: int
    start_address: int
    end_address: int
    type: str
    successors: List[int]

class XrefEntry(TypedDict):
    from_address: int
    to_address: int
    type: str
    function_name: str

class Type(TypedDict):
    name: str
    definition: str
    size: int

class Note(TypedDict):
    id: int
    file_md5: str
    address: Optional[str]
    title: str
    content: str
    timestamp: int
    tags: Optional[str]

class FileInfo(TypedDict):
    md5: str
    path: str
    name: str
    base_addr: str
    size: str
    sha256: str
    crc32: str
    filesize: str
    last_accessed: int

class Metadata(TypedDict):
    path: str
    module: str
    base: str
    size: str
    md5: str
    sha256: str
    crc32: str
    filesize: str

@mcp.tool()
def get_function_by_name(name: Annotated[str, Field(description='Name of the function to get')]) -> Function:
    """Get a function by its name"""
    return make_jsonrpc_request('get_function_by_name', name)

@mcp.tool()
def get_function_by_address(address: Annotated[int, Field(description='Address of the function to get')]) -> Function:
    """Get a function by its address"""
    return make_jsonrpc_request('get_function_by_address', address)

@mcp.tool()
def get_current_address() -> int:
    """Get the address currently selected by the user"""
    return make_jsonrpc_request('get_current_address')

@mcp.tool()
def get_current_function() -> Optional[Function]:
    """Get the function currently selected by the user"""
    return make_jsonrpc_request('get_current_function')

@mcp.tool()
def list_functions() -> list[Function]:
    """List all functions in the database"""
    return make_jsonrpc_request('list_functions')

@mcp.tool()
def decompile_function(address: Annotated[int, Field(description='Address of the function to decompile')]) -> str:
    """Decompile a function at the given address using Hex-Rays"""
    return make_jsonrpc_request('decompile_function', address)

@mcp.tool()
def disassemble_function(address: Annotated[int, Field(description='Address of the function to disassemble')]) -> str:
    """Get assembly code (address: instruction; comment) for a function"""
    return make_jsonrpc_request('disassemble_function', address)

@mcp.tool()
def get_entrypoints() -> List[Entrypoint]:
    """Get all entrypoints in the binary"""
    return make_jsonrpc_request('get_entrypoints')

@mcp.tool()
def get_function_blocks(address: Annotated[int, Field(description='Address of the function to get blocks for')]) -> List[Block]:
    """Get all basic blocks in a function"""
    return make_jsonrpc_request('get_function_blocks', address)

@mcp.tool()
def get_function_cfg(address: Annotated[int, Field(description='Address of the function to get CFG for')]) -> List[CFGNode]:
    """Get control flow graph for a function"""
    return make_jsonrpc_request('get_function_cfg', address)

@mcp.tool()
def get_xrefs_to(address: Annotated[int, Field(description='Address to get xrefs to')]) -> List[XrefEntry]:
    """Get all cross references to the given address"""
    return make_jsonrpc_request('get_xrefs_to', address)

@mcp.tool()
def get_xrefs_from(address: Annotated[int, Field(description='Address to get xrefs from')]) -> List[XrefEntry]:
    """Get all cross references from the given address"""
    return make_jsonrpc_request('get_xrefs_from', address)

@mcp.tool()
def set_decompiler_comment(address: Annotated[int, Field(description='Address in the function to set the comment for')], comment: Annotated[str, Field(description='Comment text (not shown in the disassembly)')]):
    """Set a comment for a given address in the function pseudocode"""
    return make_jsonrpc_request('set_decompiler_comment', address, comment)

@mcp.tool()
def set_disassembly_comment(address: Annotated[int, Field(description='Address in the function to set the comment for')], comment: Annotated[str, Field(description='Comment text (not shown in the pseudocode)')]):
    """Set a comment for a given address in the function disassembly"""
    return make_jsonrpc_request('set_disassembly_comment', address, comment)

@mcp.tool()
def rename_local_variable(function_address: Annotated[int, Field(description='Address of the function containing the variable')], old_name: Annotated[str, Field(description='Current name of the variable')], new_name: Annotated[str, Field(description='New name for the variable')]):
    """Rename a local variable in a function"""
    return make_jsonrpc_request('rename_local_variable', function_address, old_name, new_name)

@mcp.tool()
def rename_function(function_address: Annotated[int, Field(description='Address of the function to rename')], new_name: Annotated[str, Field(description='New name for the function')]):
    """Rename a function"""
    return make_jsonrpc_request('rename_function', function_address, new_name)

@mcp.tool()
def set_function_prototype(function_address: Annotated[int, Field(description='Address of the function')], prototype: Annotated[str, Field(description='New function prototype')]) -> bool:
    """Set a function's prototype"""
    return make_jsonrpc_request('set_function_prototype', function_address, prototype)

@mcp.tool()
def set_local_variable_type(function_address: Annotated[int, Field(description='Address of the function containing the variable')], variable_name: Annotated[str, Field(description='Name of the variable')], new_type: Annotated[str, Field(description='New type for the variable')]) -> bool:
    """Set a local variable's type"""
    return make_jsonrpc_request('set_local_variable_type', function_address, variable_name, new_type)

@mcp.tool()
def create_structure_type(name: Annotated[str, Field(description='Name of the new structure')], members: Annotated[List[Dict[str, str]], Field(description='List of structure members with name and type')], is_union: Annotated[bool, Field(description='Whether this is a union (True) or struct (False)')]=False) -> bool:
    """Create a new structure type"""
    return make_jsonrpc_request('create_structure_type', name, members, is_union)

@mcp.tool()
def get_metadata() -> Metadata:
    """Get metadata about the current IDB"""
    return make_jsonrpc_request('get_metadata')

@mcp.tool()
def repl_idapython(content: Annotated[str, Field(description='IDAPython code to run')]) -> str:
    """Run IDAPython code and return the results with stdout/stderr captured."""
    return make_jsonrpc_request('repl_idapython', content)

@mcp.tool()
def add_note(title: Annotated[str, Field(description='Title of the note')], content: Annotated[str, Field(description='Content of the note')], address: Annotated[Optional[int], Field(description='Address this note is related to (optional)')]=None, tags: Annotated[Optional[str], Field(description='Comma-separated tags for this note')]=None) -> int:
    """Add a new analysis note for the current binary"""
    return make_jsonrpc_request('add_note', title, content, address, tags)

@mcp.tool()
def update_note(note_id: Annotated[int, Field(description='ID of the note to update')], title: Annotated[Optional[str], Field(description='New title (or None to keep current)')]=None, content: Annotated[Optional[str], Field(description='New content (or None to keep current)')]=None, tags: Annotated[Optional[str], Field(description='New tags (or None to keep current)')]=None) -> bool:
    """Update an existing note"""
    return make_jsonrpc_request('update_note', note_id, title, content, tags)

@mcp.tool()
def get_notes(file_md5: Annotated[Optional[str], Field(description='MD5 of file to get notes for (or None for current file)')]=None, address: Annotated[Optional[int], Field(description='Get notes for specific address (optional)')]=None, tag: Annotated[Optional[str], Field(description='Filter notes by tag (optional)')]=None) -> List[Note]:
    """Get analysis notes for a binary"""
    return make_jsonrpc_request('get_notes', file_md5, address, tag)

@mcp.tool()
def delete_note(note_id: Annotated[int, Field(description='ID of the note to delete')]) -> bool:
    """Delete an analysis note"""
    return make_jsonrpc_request('delete_note', note_id)

@mcp.tool()
def list_analyzed_files() -> List[FileInfo]:
    """List all previously analyzed files"""
    return make_jsonrpc_request('list_analyzed_files')

