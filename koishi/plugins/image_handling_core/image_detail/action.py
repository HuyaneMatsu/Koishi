__all__ = ('ImageDetailAction',)

from scarletio import RichType


class ImageDetailAction(metaclass = RichType, rich_type_feature_flags = ~0):
    """
    Represents an tag on an image.
    
    Attributes
    ----------
    tag : `str`
        The done action's tag.
    source : `int`
        Source character.
    target : `int`
        Target character.
    """
    __slots__ = ('source', 'tag', 'target')
    
    def __new__(cls, tag, source, target):
        """
        Creates a new image detail tag.
        
        Parameters
        ----------
        tag : `str`
            The done tag.
        source : `int`
            Source character.
        target : `int`
            Target character.
        """
        self = object.__new__(cls)
        self.tag = tag
        self.source = source
        self.target = target
        return self
    
    
    def __len__(self):
        """Helper for unpacking."""
        return 3
    
    
    def __iter__(self):
        """Unpacks."""
        yield self.tag
        yield self.source
        yield self.target
    
    
    def __gt__(self, other):
        if type(self) is not type(other):
            return NotImplemented
        
        # tag
        if self.tag > other.tag:
            return True
        
        # source
        self_source = self.source
        other_source = other.source
        if not self_source:
            if other_source:
                return False
        
        else:
            if (not other_source) or (self_source > other_source):
                return True
        
        # target
        self_target = self.target
        other_target = other.target
        if not self_target:
            if other_target:
                return False
        
        else:
            if (not other_target) or (self_target > other_target):
                return True
        
        return False
    
    
    def iter_characters(self):
        """
        Iterates over the characters registered into the tag.
        
        This method is an iterable generator.
        
        Yields
        ------
        character : `int`
        """
        source = self.source
        if source:
            yield source
        
        target = self.target
        if target:
            yield target
