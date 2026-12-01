__all__ = ('ImageDetailMatcherBase',)

from scarletio import RichType


class ImageDetailMatcherBase(metaclass = RichType, rich_type_feature_flags = ~0):
    """
    Base class for image detail matching.
    """
    __slots__ = ()
    
    def __new__(cls):
        """
        Creates a new image detail matcher.
        """
        return object.__new__(cls)
    
    
    def get_match_rate(self, image_detail):
        """
        Gets the match rate for the given image detail.
        
        Parameters
        ----------
        image_detail : ``ImageDetailBase``
            The image detail to match.
        
        Returns
        -------
        match_rate : `int`
        """
        match_rate = 0
        for image_detail_action in image_detail.iter_actions():
            match_rate = max(match_rate, self.get_match_rate_action(image_detail_action))
        
        return match_rate
    
    
    def get_match_rate_action(self, image_detail_action):
        """
        Gets the match rate for the given image detail action.
        
        Parameters
        ----------
        image_detail_action : ``ImageDetailAction``
            Action to match.
        
        Returns
        -------
        match_rate : `int`
        """
        return 0
