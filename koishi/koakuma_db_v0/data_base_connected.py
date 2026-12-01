__all__ = (
    'data_base_create', 'data_base_create_or_connect', 'data_base_connect', 'data_base_connected_ensure_clean',
    'data_base_connected_entry_create', 'data_base_connected_entry_delete', 'data_base_connected_entry_modify',
    'data_base_connected_save', 'data_base_connected_transhumance',
)

from collections import _tuplegetter as TupleGetter
from functools import partial as partial_function
from os.path import abspath as get_absolute_path, exists, isfile as is_file

from scarletio import RICH_TYPE_FEATURE_FLAG_ATTRIBUTE_ERROR, RichType
from scarletio import get_event_loop

from .constants import DATABASE_READING_ERROR_CODE_FIELDS_DESCRIPTION_MISMATCH
from .data_base_reader import DataBaseReader, data_base_reader_begin, data_base_reader_skip
from .data_base_reading_error import DataBaseReadingError
from .data_type_ids import DATA_TYPE_ID_ENTRY_ID
from .data_types import ENTRY_HEAD, FIELDS_DESCRIPTION, HEADER
from .helpers import build_length_bytes, build_space_bytes, get_length_encoded_byte_count
from .structure import get_fields_description


def _open_sync(file_path):
    """
    Opens the file for reading and writing.
    
    Parameters
    ----------
    file_path : `str`
        Path to the file.
    
    Returns
    -------
    sync_io : `_io._IOBase`
    """
    return open(file_path, 'rb+')


def _get_initial_data(entry_type):
    """
    Creates data base initial data.
    
    Parameters
    ----------
    entry_type : ``instance<instance<EntryStructure>>``
    
    Returns
    -------
    initial_data : `bytes`
    """
    return b''.join([
        b'\000' * 16,
        *FIELDS_DESCRIPTION.producer(get_fields_description(entry_type.__fields__)),
    ])


async def data_base_connect(file_path, entry_type, position):
    """
    Connects the data base to the given path.
    
    This function is a coroutine.
    
    Parameters
    ----------
    file_path : `str`
        Path to the file.
    
    entry_type : ``instance<instance<EntryStructure>>``
        Data base entry type to match and read into.
    
    position : `int`
        Position to start reading at.
    
    Returns
    -------
    data_base_connected : ``DataBaseConnected``
    
    Raises
    ------
    DataBaseReadingError
    """
    file_path = get_absolute_path(file_path)
    event_loop = get_event_loop()
    sync_io = await event_loop.run_in_executor(partial_function(_open_sync, file_path))
    entry_count_allocated, entry_count_created, entries, spaces, end_position = await _data_base_read(
        event_loop, entry_type, sync_io, position
    )
    return data_base_connected_create(
        file_path,
        entry_type,
        event_loop,
        sync_io,
        position,
        end_position,
        entry_count_allocated,
        entry_count_created,
        entries,
        spaces,
    )


def _open_and_write_initial_data_sync(file_path, position, initial_data):
    """
    Writes initial data to the data base.
    
    Parameters
    ----------
    file_path : `str`
        Path to the file.
    
    position : `int`
        Position to start writing at.
    
    initial_data : `bytes`
        Data to write initially.
    
    Returns
    -------
    sync_io : `_io._IOBase`
    """
    sync_io = open(file_path, 'wb+')
    sync_io.seek(position)
    sync_io.write(initial_data)
    sync_io.flush()
    return sync_io


async def data_base_create(file_path, entry_type, position):
    """
    Creates a new data base.
    
    This function is a coroutine.
    
    file_path : `str`
        Path to the file.
    
    entry_type : ``instance<instance<EntryStructure>>``
        Data base entry type to match and read into.
    
    position : `int`
        Position to start reading at.
    
    Returns
    -------
    data_base_connected : ``DataBaseConnected``
    """
    file_path = get_absolute_path(file_path)
    event_loop = get_event_loop()
    initial_data = _get_initial_data(entry_type)
    sync_io = await event_loop.run_in_executor(
        partial_function(_open_and_write_initial_data_sync, file_path, position, initial_data)
    )
    
    return data_base_connected_create(
        file_path,
        entry_type,
        event_loop,
        sync_io,
        position,
        position + len(initial_data),
        0,
        0,
        {},
        {},
    )


async def data_base_create_or_connect(file_path, entry_type, position):
    """
    Function to either create or connect to a data base.
    
    This function is a coroutine.
    
    Parameters
    ----------
    file_path : `str`
        Path to the file.
    
    entry_type : ``instance<instance<EntryStructure>>``
        Data base entry type to match and read into.
    
    position : `int`
        Position to start reading at.
    
    Returns
    -------
    data_base_connected : ``DataBaseConnected``
    """
    file_path = get_absolute_path(file_path)
    event_loop = get_event_loop()
    while True:
        if not exists(file_path):
            initial_data = _get_initial_data(entry_type)
            sync_io = await event_loop.run_in_executor(
                partial_function(_open_and_write_initial_data_sync, file_path, position, initial_data)
            )
            
            end_position = position + len(initial_data)
            entry_count_allocated = 0
            entry_count_created = 0
            entries = {}
            spaces = {}
            break
        
        if is_file(file_path):
            sync_io = await event_loop.run_in_executor(partial_function(_open_sync, file_path))
            entry_count_allocated, entry_count_created, entries, spaces, end_position = await _data_base_read(
                event_loop, entry_type, sync_io, position
            )
            break
        
        raise RuntimeError(f'{file_path!r} exists, but not a file.')
    
    return data_base_connected_create(
        file_path,
        entry_type,
        event_loop,
        sync_io,
        position,
        end_position,
        entry_count_allocated,
        entry_count_created,
        entries,
        spaces,
    )


async def _data_base_read(event_loop, entry_type, sync_io, position):
    """
    Reads the data base.
    
    This function is a coroutine.
    
    Parameters
    ----------
    event_loop : ``EventThread``
        The event loop to use.
    
    entry_type : ``instance<instance<EntryStructure>>``
        Data base entry type to match and read into.
    
    sync_io : `_io._IOBase`
        Io to use.
    
    position : `int`
        Position to start reading at.
    
    Returns
    -------
    entry_count_allocated_and_entry_count_created_and_entries_and_spaces_and_end_position : ``(int, int, dict<int, entry_type>, dict<int, list<int>>, int)``
    
    Raises
    ------
    DataBaseReadingError
    """
    data_base_reader = DataBaseReader(event_loop, sync_io)
    data_base_reader_begin(data_base_reader, position)
    
    entry_count_allocated, entry_count_created = await HEADER.reader(data_base_reader)
    
    fields_description_received = await FIELDS_DESCRIPTION.reader(data_base_reader)
    fields_description_expected = get_fields_description(entry_type.__fields__)
    if fields_description_received != fields_description_expected:
        raise DataBaseReadingError(
            DATABASE_READING_ERROR_CODE_FIELDS_DESCRIPTION_MISMATCH,
            (fields_description_expected, fields_description_received),
        )
    
    readers = (*(field.data_type.reader for field in entry_type.__fields__),)
    
    entries = {}
    spaces = {}
    
    for _ in range(entry_count_allocated):
        space, starting_position, entry_length = await ENTRY_HEAD.reader(data_base_reader)
        if space:
            await data_base_reader_skip(data_base_reader, entry_length)
            
            try:
                spaces_for_length = spaces[entry_length]
            except KeyError:
                spaces[entry_length] = spaces_for_length = []
            spaces_for_length.append(starting_position)
            continue
        
        entry_values = [starting_position, entry_length]
        for reader in readers:
            field_value = await reader(data_base_reader)
            entry_values.append(field_value)
        
        entries[entry_values[2]] = entry_type(entry_values)
        continue
    
    return entry_count_allocated, entry_count_created, entries, spaces, data_base_reader.position


def _make_serialised_entry_parts(entry_type, entry_values):
    """
    Makes serialised entry parts. The returned list's first element is empty, able to be replaced.
    
    Parameters
    ----------
    entry_type : ``instance<instance<EntryStructure>>``
        Data base entry type to match and read into.
    
    entry_values : `list<*(int, int, int), *iterable<object>>`
        Entry values.
    
    Returns
    -------
    parts : `list<bytes>`
    """
    serialised_entry_parts = [b'']
    
    index = 2
    for field in entry_type.__fields__:
        serialised_entry_parts.extend(field.data_type.producer(entry_values[index]))
        index += 1
    
    return serialised_entry_parts


def _write_write_queue_sync(sync_io, write_queue):
    """
    Writes write queue sync.
    
    sync_io : `_io._IOBase`
        Io to use.
    
    write_queue : `list<(int, bytes)>`
        Location - data pairs.
    """
    for start_position, data in write_queue:
        sync_io.seek(start_position)
        sync_io.write(data)
    
    sync_io.flush()


def _mark_as_space(data_base_connected, start_position, entry_length):
    """
    Marks the location of length as space.
    
    Parameters
    ----------
    data_base_connected : ``DataBaseConnected``
        The connected data base.
    
    start_position : `int`
        The position where the space starts.
    
    entry_length : `int`
        Entry length that can fit in size.
    """
    length_bytes = build_space_bytes(entry_length)
    
    spaces = data_base_connected.spaces
    try:
        spaces_for_length = spaces[entry_length]
    except KeyError:
        spaces[entry_length] = spaces_for_length = []
    
    spaces_for_length.append(start_position)
    
    if start_position >= data_base_connected.end_position_real:
        length_bytes += b'\000' * entry_length
    
    _insert_to_write_queue(data_base_connected, start_position, length_bytes)


def _find_insertion_fit(data_base_connected, header_length, entry_length):
    """
    Finds a place in the data base to fit an entry of the given size.
    
    Parameters
    ----------
    data_base_connected : ``DataBaseConnected``
        The connected data base.
    
    header_length : `int`
        The entry's header's size.
    
    entry_length : `int`
        Entry length that can fit in size.
    
    Returns
    -------
    start_position : `int`
    """
    spaces = data_base_connected.spaces
    try:
        spaces_for_length = spaces[entry_length]
    except KeyError:
        start_position = data_base_connected.end_position
        data_base_connected.end_position = start_position + header_length + entry_length
        data_base_connected.entry_count_allocated += 1
    else:
        start_position = spaces_for_length.pop()
        if not spaces_for_length:
            del spaces[entry_length]
    
    return start_position


def _insert_to_write_queue(data_base_connected, start_position, data):
    """
    Inserts a write action to the write queue.
    
    Parameters
    ----------
    data_base_connected : ``DataBaseConnected``
        The connected data base.
    
    start_position : `int`
        Position to start writing at.
    
    data : `bytes`
        Data to write.
    """
    write_queue = data_base_connected.write_queue
    if (write_queue is None):
        data_base_connected.write_queue = write_queue = []
    
    item = (start_position, data)
    for index in range(len(write_queue)):
        if write_queue[index][0] == start_position:
            write_queue[index] = item
            break
    else:
        write_queue.append(item)


def data_base_connected_entry_create(data_base_connected, values):
    """
    Crates a data base entry.
    
    Parameters
    ----------
    data_base_connected : ``DataBaseConnected``
        The connected data base.
    
    values : `None | iterable<str, object>`
        Values to create the entry with.
    
    Returns
    -------
    entry : `data_base_connected.entry_type`
    """
    entry_id = data_base_connected.entry_count_created + 1
    
    entry_type = data_base_connected.entry_type
    entry_values = [0, 0, entry_id]
    
    fields = entry_type.__fields__
    for index in range(1, len(fields)):
        field = fields[index]
        
        hit = False
        if (values is not None):
            field_name = field.name
            for key, value in values:
                if key == field_name:
                    hit = True
                    break
        
        if not hit:
            data_type = field.data_type
            if data_type.type_representation_nullable:
                value = None
            else:
                value = data_type.type_representation()
        
        else:
            if __debug__:
                data_type = field.data_type
                type_representation = data_type.type_representation
                type_representation_nullable = data_type.type_representation_nullable
                type_representation_wrapped_into_list = data_type.type_representation_wrapped_into_list
                
                if type_representation_wrapped_into_list:
                    if (value is not None):
                        assert (type(value) is tuple)
                        for element in value:
                            assert (type(element) is type_representation)
                else:
                    if type_representation_nullable:
                        assert (value is None) or (type(value) is type_representation)
                    else:
                        assert (type(value) is type_representation)
        
        entry_values.append(value)
    
    data_base_connected.entry_count_created = entry_id
    
    serialised_entry_parts = _make_serialised_entry_parts(entry_type, entry_values)
    
    entry_length = sum(len(part) for part in serialised_entry_parts)
    
    length_bytes = build_length_bytes(entry_length)
    serialised_entry_parts[0] = length_bytes
    
    header_length = len(length_bytes)
    serialised_entry = b''.join(serialised_entry_parts)
    serialised_entry_parts = None
    start_position = _find_insertion_fit(data_base_connected, header_length, entry_length)
    
    entry_values[0] = start_position
    entry_values[1] = entry_length
    _insert_to_write_queue(data_base_connected, start_position, serialised_entry)
    entry = entry_type(entry_values)
    data_base_connected.entries[entry_id] = entry
    return entry


def data_base_connected_entry_modify(data_base_connected, entry, changes):
    """
    Modified a data base entry.
    
    Parameters
    ----------
    data_base_connected : ``DataBaseConnected``
        The connected data base.
    
    entry : `data_base_connected.entry_type`
        The entry to modify.
    
    changes : `iterable<(str, object>)`
        Fields to modify the entry with.
    
    Returns
    -------
    entry : `data_base_connected.entry_type`
    """
    entry_type = data_base_connected.entry_type
    start_position_old = entry[0]
    entry_length_old = entry[1]
    entry_id = entry[2]
    entry_values = [start_position_old, entry_length_old, entry_id]
    length_difference = 0
    
    fields = entry_type.__fields__
    for index in range(1, len(fields)):
        field = fields[index]
        data_type = field.data_type
        old_value = entry[index + 2]
        
        field_name = field.name
        for key, new_value in changes:
            if key == field_name:
                get_length = data_type.get_length
                length_difference += get_length(new_value) - get_length(old_value)
                break
        else:
            new_value = old_value
        
        entry_values.append(new_value)
    
    
    if length_difference == 0:
        start_position_new = start_position_old
        entry_length_new = entry_length_old
    else:
        _mark_as_space(data_base_connected, start_position_old, entry_length_old)
        entry_length_new = entry[1] + length_difference
        length_bytes = build_length_bytes(entry_length_new)
        header_length = len(length_bytes)
        start_position_new = _find_insertion_fit(data_base_connected, header_length, entry_length_new)
        
        entry_values[0] = start_position_new
        entry_values[1] = entry_length_new
    
    serialised_entry_parts = _make_serialised_entry_parts(entry_type, entry_values)
    serialised_entry_parts[0] = build_length_bytes(entry_length_new)
    serialised_entry = b''.join(serialised_entry_parts)
    serialised_entry_parts = None
    _insert_to_write_queue(data_base_connected, start_position_new, serialised_entry)
    entry = entry_type(entry_values)
    data_base_connected.entries[entry_id] = entry
    return entry


def data_base_connected_entry_delete(data_base_connected, entry):
    """
    Modified a data base entry.
    
    Parameters
    ----------
    data_base_connected : ``DataBaseConnected``
        The connected data base.
    """
    try:
        del data_base_connected.entries[entry[2]]
    except KeyError:
        pass
    else:
        _mark_as_space(data_base_connected, entry[0], entry[1])


async def data_base_connected_save(data_base_connected):
    """
    Saves the write queue of the connected data base.
    
    This function is a coroutine.
    
    Parameters
    ----------
    data_base_connected : ``DataBaseConnected``
        Connected data base to work with.
    """
    write_queue = data_base_connected.write_queue
    if (write_queue is None):
        return
    
    write_queue.append((
        data_base_connected.start_position,
        (
            data_base_connected.entry_count_allocated.to_bytes(8, 'little') +
            data_base_connected.entry_count_created.to_bytes(8, 'little')
        ),
    ))
    data_base_connected.write_queue = None
    data_base_connected.end_position_real = data_base_connected.end_position
    await data_base_connected.event_loop.run_in_executor(
        partial_function(_write_write_queue_sync, data_base_connected.sync_io, write_queue)
    )


def data_base_connected_transhumance(data_base_connected_source, data_base_connected_target, transitions):
    """
    Moves the livestock from one grazing ground to an other.
    
    Parameters
    ----------
    data_base_connected_source : ``DataBaseConnected``
    data_base_connected_target : ``DataBaseConnected``
    transitions : ``None | iterable<(str, FunctionType)>`
    """
    assert data_base_connected_target.entry_count_created == 0
    assert data_base_connected_target.write_queue is None
    
    entry_type_source = data_base_connected_source.entry_type
    entry_type_target = data_base_connected_target.entry_type
    fields_source = entry_type_source.__fields__
    fields_target = entry_type_target.__fields__
    
    # Collect id extractor since that is required and we know how it works.
    for field_source in fields_source:
        if field_source.data_type.id == DATA_TYPE_ID_ENTRY_ID:
            break
    else:
        field_source = None
    assert field_source is not None
    
    entry_id_descriptor = getattr(entry_type_source, field_source.name)
    
    # Collect additional field extractors.
    field_extractors = []
    for field_target in fields_target:
        data_type = field_target.data_type
        if data_type.id == DATA_TYPE_ID_ENTRY_ID:
            continue
        
        field_name = field_target.name
        
        while True:
            herding_mode = 0
            
            if (transitions is not None):
                for transitioned_field_name, transitioner in transitions:
                    if transitioned_field_name == field_name:
                        herding_mode = 1
                        herder = transitioner
                        break
            
            if herding_mode:
                break
            
            for field_source in fields_source:
                if field_source.name == field_name and field_source.data_type == data_type:
                    herding_mode = 2
                    herder = getattr(entry_type_source, field_name)
                    break
            
            if herding_mode:
                break
            
            if data_type.type_representation_nullable:
                herder = None
            else:
                herder = data_type.type_representation()
            break
            
        field_extractors.append((herding_mode, herder))
    
    end_position = data_base_connected_target.end_position
    data_base_connected_target.write_queue = write_queue = []
    
    # Transfer data.
    for entry in data_base_connected_source.entries.values():
        entry_id = TupleGetter.__get__(entry_id_descriptor, entry, entry_type_source)
        entry_values = [end_position, 0, entry_id]
        for herding_mode, herder in field_extractors:
            if herding_mode == 2:
                value = TupleGetter.__get__(herder, entry, entry_type_source)
            elif herding_mode == 1:
                value = herder(entry)
            else:
                value = herder
            
            entry_values.append(value)
            continue
        
        serialised_entry_parts = _make_serialised_entry_parts(entry_type_target, entry_values)
        entry_length = sum(len(part) for part in serialised_entry_parts)
        
        length_bytes = build_length_bytes(entry_length)
        serialised_entry_parts[0] = length_bytes
        
        header_length = len(length_bytes)
        serialised_entry = b''.join(serialised_entry_parts)
        
        entry_values[1] = entry_length
        data_base_connected_target.entries[entry_id] = entry_type_target(entry_values)
        
        write_queue.append((end_position, serialised_entry))
        end_position += header_length + entry_length
        continue
    
    # Update the target data base.
    data_base_connected_target.entry_count_created = data_base_connected_source.entry_count_created
    data_base_connected_target.entry_count_allocated = len(data_base_connected_source.entries)
    data_base_connected_target.end_position = end_position
    return


def data_base_connected_ensure_clean(data_base_connected):
    """
    Ensures that the data base is clean (there is no leftover data in spaces).
    
    Parameters
    ----------
    data_base_connected : ``DataBaseConnected``
    """
    for length, positions in data_base_connected.spaces.items():
        length_bytes_length = get_length_encoded_byte_count(length)
        data = b'\000' * length
        for position in positions:
            _insert_to_write_queue(data_base_connected, position + length_bytes_length, data)


class DataBaseConnected(metaclass = RichType, rich_type_feature_flags = RICH_TYPE_FEATURE_FLAG_ATTRIBUTE_ERROR):
    """
    A connected data base.
    
    Attributes
    ----------
    end_position : `int`
        Where the data base ends in the file.
    
    end_position_real : `int`
        Where the file currently ends.
    
    entries : `dict<int, .entry_type>`
        The entries of the data base.
    
    entry_count_allocated : `int`
        How much entries are allocated.
    
    entry_count_created : `int`
        How much entries were created.
    
    entry_type : ``EntryStructure``
        The held entries' type.
    
    event_loop : ``EventThread``
        Event loop used for writing / reading.
    
    file_path : `str`
        The location of the data base.
    
    spaces : `dict<int, list<int>>`
        Unused allocations.
    
    start_position : `int`
        Where the data base starts in the file.
    
    sync_io : `_io._IOBase`
        Io to use.
    
    write_queue : `None | list<(int, bytes)>`
        Location - data pairs.
    """
    __slots__ = (
        'end_position', 'end_position_real', 'entries', 'entry_count_allocated', 'entry_count_created', 'entry_type',
        'event_loop', 'file_path', 'spaces', 'start_position', 'sync_io', 'write_queue'
    )
    
    def __repr__(self):
        """Returns repr(self)."""
        repr_parts = ['<', type(self).__name__]
        
        repr_parts.append(' file_path = ')
        repr_parts.append(repr(self.file_path))
        
        repr_parts.append(', entry_type = ')
        repr_parts.append(self.entry_type.__name__)
        
        repr_parts.append('>')
        return ''.join(repr_parts)


def data_base_connected_create(
    file_path,
    entry_type,
    event_loop,
    sync_io,
    start_position,
    end_position,
    entry_count_allocated,
    entry_count_created,
    entries,
    spaces,
):
    """
    Creates a new connected data base.
    
    Parameters
    ----------
    file_path : `str`
        The location of the data base.
        
    entry_type : ``EntryStructure``
        The held entries' type.
    
    event_loop : ``EventThread``
        Event loop used for writing / reading.
    
    sync_io : `_io._IOBase`
        Io to use.
    
    start_position : `int`
        Where the data base starts in the file.
    
    end_position : `int`
        Where the data base ends in the file.
    
    entry_count_allocated : `int`
        How much entries are allocated.
    
    entry_count_created : `int`
        How much entries were created.
    
    entries : `dict<int, .entry_type>`
        The entries of the data base.
    
    spaces : `dict<int, list<int>>`
        Unused allocations.
    
    Returns
    -------
    data_base_connected : ``DataBaseConnected``
    """
    data_base_connected = object.__new__(DataBaseConnected)
    data_base_connected.end_position = end_position
    data_base_connected.end_position_real = end_position
    data_base_connected.entries = entries
    data_base_connected.entry_count_allocated = entry_count_allocated
    data_base_connected.entry_count_created = entry_count_created
    data_base_connected.entry_type = entry_type
    data_base_connected.event_loop = event_loop
    data_base_connected.file_path = file_path
    data_base_connected.spaces = spaces
    data_base_connected.start_position = start_position
    data_base_connected.sync_io = sync_io
    data_base_connected.write_queue = None
    return data_base_connected
