__all__ = ('ImageDetailMatcherCustom',)

from scarletio import copy_docs

from .base import ImageDetailMatcherBase


class ImageDetailMatcherCustom(ImageDetailMatcherBase):
    """
    Custom image detail matcher.
    
    Attributes
    ----------
    action_tag : `None | str`
        Action tag to match.
    source : `int`
        Source user to match.
    name : `None | str`
        Name to match.
    target : `int`
        Target user to match.
    """
    __slots__ = ('action_tag', 'source', 'name', 'target')
    
    def __new__(cls, action_tag, source, target, name):
        """
        Creates a new custom image detail matcher.
        
        Parameters
        ----------
        action_tag : `None | str`
            Action tag to match.
        source : `int`
            Source user to match.
        target : `int`
            Target user to match.
        name : `None | str`
            Name to match.
        """
        self = object.__new__(cls)
        self.action_tag = action_tag
        self.source = source
        self.target = target
        self.name = name
        return self
    
    
    @copy_docs(ImageDetailMatcherBase.get_match_rate)
    def get_match_rate(self, image_detail):
        if not ImageDetailMatcherBase.get_match_rate(self, image_detail):
            return 0
        
        # name
        name = self.name
        if (name is not None) and (not image_detail.name.startswith(name)):
            return 0
        
        return 1
    
    
    @copy_docs(ImageDetailMatcherBase.get_match_rate_action)
    def get_match_rate_action(self, image_detail_action):
        # action_tag
        action_tag = self.action_tag
        if (action_tag is not None) and (action_tag != image_detail_action.tag):
            return 0
        
        # source
        source = self.source
        if source and (source != image_detail_action.source):
            return 0
        
        # target
        target = self.target
        if target and (target != image_detail_action.target):
            return 0
        
        return 1
