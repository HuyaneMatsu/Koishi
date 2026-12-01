__all__ = ('ImageDetailMatcherContextSensitive',)

from scarletio import copy_docs

from .base import ImageDetailMatcherBase
from .constants import WEIGHT_DIRECT_MATCH, WEIGHT_NONE_MATCH, WEIGHT_OPPOSITE_MATCH


class ImageDetailMatcherContextSensitive(ImageDetailMatcherBase):
    """
    Context sensitive image detail matcher.
    
    Attributes
    ----------
    sources : `None | set<int>`
        Touhou character source system names to match.
    targets : `None | set<int>`
        Touhou character target system names to match.
    """
    __slots__ = ('sources', 'targets')
    
    def __new__(cls, sources, targets):
        """
        Creates a new context sensitive image detail matcher.
        
        Parameters
        ----------
        sources : `None | set<int>`
            Touhou character source system names to match.
        targets : `None | set<int>`
            Touhou character target system names to match.
        """
        self = object.__new__(cls)
        self.sources = sources
        self.targets = targets
        return self
    
    
    @copy_docs(ImageDetailMatcherBase.get_match_rate_action)
    def get_match_rate_action(self, image_detail_action):
        match_rate = 0
        sources = self.sources
        targets = self.targets
        
        # source
        source = image_detail_action.source
        if not source:
            match_rate += WEIGHT_NONE_MATCH
        else:
            if (sources is not None) and (source in sources):
                match_rate += WEIGHT_DIRECT_MATCH
        
            if (targets is not None) and (source in targets):
                match_rate += WEIGHT_OPPOSITE_MATCH
        
        # target
        target = image_detail_action.target
        if not target:
            match_rate += WEIGHT_NONE_MATCH
        else:
            if (targets is not None) and (target in targets):
                match_rate += WEIGHT_DIRECT_MATCH
            
            if (sources is not None) and (target in sources):
                match_rate += WEIGHT_OPPOSITE_MATCH
        
        return match_rate
