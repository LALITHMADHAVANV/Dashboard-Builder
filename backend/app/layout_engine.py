<<<<<<< HEAD
"""
Layout Engine - Grid validation and widget positioning
Handles responsive grid rules (12/8/4 columns) and auto-wrapping
"""
from typing import List, Dict, Tuple, Optional
from dataclasses import dataclass


@dataclass
class GridPosition:
    """Represents a widget position in the grid"""
    widget_id: int
    x: int
    y: int
    width: int
    height: int
    
    def occupies(self, col: int, row: int) -> bool:
        """Check if this position occupies a specific grid cell"""
        return (self.x <= col < self.x + self.width and
                self.y <= row < self.y + self.height)


class LayoutEngine:
    """
    Handles grid-based layout calculations and validation
    Supports responsive grid (12/8/4 columns)
    """
    
    # Responsive grid configurations
    GRID_CONFIGS = {
        "desktop": 12,
        "tablet": 8,
        "mobile": 4
    }
    
    def __init__(self, columns: int = 12):
        """
        Initialize layout engine
        
        Args:
            columns: Number of grid columns (4, 8, or 12)
        """
        if columns not in [4, 8, 12]:
            raise ValueError("Columns must be 4, 8, or 12")
        self.columns = columns
    
    @staticmethod
    def get_responsive_columns(breakpoint: str) -> int:
        """
        Get grid columns for a responsive breakpoint
        
        Args:
            breakpoint: 'desktop' (12), 'tablet' (8), or 'mobile' (4)
        
        Returns:
            Number of columns for the breakpoint
        """
        return LayoutEngine.GRID_CONFIGS.get(breakpoint, 12)
    
    def validate_position(self, widget: GridPosition) -> Tuple[bool, Optional[str]]:
        """
        Validate if a widget position is valid
        
        Args:
            widget: GridPosition to validate
        
        Returns:
            Tuple of (is_valid, error_message)
        """
        # Check width
        if widget.width < 1 or widget.width > self.columns:
            return False, f"Width must be between 1 and {self.columns}"
        
        # Check height
        if widget.height < 1 or widget.height > 12:
            return False, "Height must be between 1 and 12"
        
        # Check x position
        if widget.x < 0 or widget.x >= self.columns:
            return False, f"X position must be between 0 and {self.columns - 1}"
        
        # Check y position (no upper limit for vertical scrolling)
        if widget.y < 0:
            return False, "Y position must be non-negative"
        
        # Check if widget fits within grid width
        if widget.x + widget.width > self.columns:
            return False, f"Widget extends beyond grid width (max: {self.columns})"
        
        return True, None
    
    def check_overlap(self, widgets: List[GridPosition], new_widget: GridPosition) -> Tuple[bool, Optional[List[int]]]:
        """
        Check if a widget overlaps with existing widgets
        
        Args:
            widgets: List of existing widget positions
            new_widget: Widget position to check
        
        Returns:
            Tuple of (has_overlap, overlapping_widget_ids)
        """
        overlapping_ids = []
        
        for widget in widgets:
            if self._rectangles_overlap(
                new_widget.x, new_widget.y, new_widget.width, new_widget.height,
                widget.x, widget.y, widget.width, widget.height
            ):
                overlapping_ids.append(widget.widget_id)
        
        return len(overlapping_ids) > 0, overlapping_ids if overlapping_ids else None
    
    @staticmethod
    def _rectangles_overlap(x1: int, y1: int, w1: int, h1: int,
                            x2: int, y2: int, w2: int, h2: int) -> bool:
        """Check if two rectangles overlap"""
        return not (x1 + w1 <= x2 or x2 + w2 <= x1 or
                   y1 + h1 <= y2 or y2 + h2 <= y1)
    
    def auto_wrap_widgets(self, widgets: List[GridPosition]) -> List[GridPosition]:
        """
        Automatically reposition widgets to prevent overlap
        Uses a greedy algorithm to place widgets
        
        Args:
            widgets: List of widget positions
        
        Returns:
            List of repositioned widgets
        """
        sorted_widgets = sorted(widgets, key=lambda w: (w.y, w.x))
        positioned = []
        
        for widget in sorted_widgets:
            # Try to place at current position
            is_valid, _ = self.validate_position(widget)
            has_overlap, _ = self.check_overlap(positioned, widget)
            
            if is_valid and not has_overlap:
                positioned.append(widget)
            else:
                # Find next available position
                new_position = self._find_next_position(positioned, widget)
                if new_position:
                    positioned.append(new_position)
        
        return positioned
    
    def _find_next_position(self, positioned_widgets: List[GridPosition],
                            widget: GridPosition) -> Optional[GridPosition]:
        """
        Find the next available position for a widget
        Uses bottom-left algorithm (BL)
        
        Args:
            positioned_widgets: List of already positioned widgets
            widget: Widget to position
        
        Returns:
            New GridPosition or None if cannot fit
        """
        # Try each row from top to bottom
        max_y = max([w.y + w.height for w in positioned_widgets], default=0)
        
        for y in range(0, max_y + 2):
            for x in range(0, self.columns - widget.width + 1):
                test_widget = GridPosition(
                    widget_id=widget.widget_id,
                    x=x, y=y,
                    width=widget.width,
                    height=widget.height
                )
                
                is_valid, _ = self.validate_position(test_widget)
                has_overlap, _ = self.check_overlap(positioned_widgets, test_widget)
                
                if is_valid and not has_overlap:
                    return test_widget
        
        return None
    
    def calculate_grid_height(self, widgets: List[GridPosition]) -> int:
        """
        Calculate total grid height needed
        
        Args:
            widgets: List of positioned widgets
        
        Returns:
            Total height in grid units
        """
        if not widgets:
            return 0
        
        max_bottom = max(w.y + w.height for w in widgets)
        return max_bottom
    
    def get_responsive_layout(self, widgets: List[GridPosition],
                             from_columns: int, to_columns: int) -> List[GridPosition]:
        """
        Convert layout from one grid size to another
        
        Args:
            widgets: List of widget positions
            from_columns: Original number of columns
            to_columns: Target number of columns
        
        Returns:
            List of repositioned widgets for new grid
        """
        if from_columns == to_columns:
            return widgets
        
        # Scale positions proportionally
        scaled_widgets = []
        scale_factor = to_columns / from_columns
        
        for widget in widgets:
            scaled_widget = GridPosition(
                widget_id=widget.widget_id,
                x=int(widget.x * scale_factor),
                y=widget.y,
                width=max(1, int(widget.width * scale_factor)),
                height=widget.height
            )
            scaled_widgets.append(scaled_widget)
        
        # Reposition to avoid overlaps
        return self.auto_wrap_widgets(scaled_widgets)
    
    def validate_layout(self, widgets: List[GridPosition]) -> Tuple[bool, List[str]]:
        """
        Validate an entire layout
        
        Args:
            widgets: List of widget positions to validate
        
        Returns:
            Tuple of (is_valid, list_of_errors)
        """
        errors = []
        
        for widget in widgets:
            is_valid, error = self.validate_position(widget)
            if not is_valid:
                errors.append(f"Widget {widget.widget_id}: {error}")
        
        # Check for overlaps
        for i, widget1 in enumerate(widgets):
            for widget2 in widgets[i + 1:]:
                if self._rectangles_overlap(
                    widget1.x, widget1.y, widget1.width, widget1.height,
                    widget2.x, widget2.y, widget2.width, widget2.height
                ):
                    errors.append(f"Widgets {widget1.widget_id} and {widget2.widget_id} overlap")
        
        return len(errors) == 0, errors
=======
"""
Layout Engine - Grid validation and widget positioning
Handles responsive grid rules (12/8/4 columns) and auto-wrapping
"""
from typing import List, Dict, Tuple, Optional
from dataclasses import dataclass


@dataclass
class GridPosition:
    """Represents a widget position in the grid"""
    widget_id: int
    x: int
    y: int
    width: int
    height: int
    
    def occupies(self, col: int, row: int) -> bool:
        """Check if this position occupies a specific grid cell"""
        return (self.x <= col < self.x + self.width and
                self.y <= row < self.y + self.height)


class LayoutEngine:
    """
    Handles grid-based layout calculations and validation
    Supports responsive grid (12/8/4 columns)
    """
    
    # Responsive grid configurations
    GRID_CONFIGS = {
        "desktop": 12,
        "tablet": 8,
        "mobile": 4
    }
    
    def __init__(self, columns: int = 12):
        """
        Initialize layout engine
        
        Args:
            columns: Number of grid columns (4, 8, or 12)
        """
        if columns not in [4, 8, 12]:
            raise ValueError("Columns must be 4, 8, or 12")
        self.columns = columns
    
    @staticmethod
    def get_responsive_columns(breakpoint: str) -> int:
        """
        Get grid columns for a responsive breakpoint
        
        Args:
            breakpoint: 'desktop' (12), 'tablet' (8), or 'mobile' (4)
        
        Returns:
            Number of columns for the breakpoint
        """
        return LayoutEngine.GRID_CONFIGS.get(breakpoint, 12)
    
    def validate_position(self, widget: GridPosition) -> Tuple[bool, Optional[str]]:
        """
        Validate if a widget position is valid
        
        Args:
            widget: GridPosition to validate
        
        Returns:
            Tuple of (is_valid, error_message)
        """
        # Check width
        if widget.width < 1 or widget.width > self.columns:
            return False, f"Width must be between 1 and {self.columns}"
        
        # Check height
        if widget.height < 1 or widget.height > 12:
            return False, "Height must be between 1 and 12"
        
        # Check x position
        if widget.x < 0 or widget.x >= self.columns:
            return False, f"X position must be between 0 and {self.columns - 1}"
        
        # Check y position (no upper limit for vertical scrolling)
        if widget.y < 0:
            return False, "Y position must be non-negative"
        
        # Check if widget fits within grid width
        if widget.x + widget.width > self.columns:
            return False, f"Widget extends beyond grid width (max: {self.columns})"
        
        return True, None
    
    def check_overlap(self, widgets: List[GridPosition], new_widget: GridPosition) -> Tuple[bool, Optional[List[int]]]:
        """
        Check if a widget overlaps with existing widgets
        
        Args:
            widgets: List of existing widget positions
            new_widget: Widget position to check
        
        Returns:
            Tuple of (has_overlap, overlapping_widget_ids)
        """
        overlapping_ids = []
        
        for widget in widgets:
            if self._rectangles_overlap(
                new_widget.x, new_widget.y, new_widget.width, new_widget.height,
                widget.x, widget.y, widget.width, widget.height
            ):
                overlapping_ids.append(widget.widget_id)
        
        return len(overlapping_ids) > 0, overlapping_ids if overlapping_ids else None
    
    @staticmethod
    def _rectangles_overlap(x1: int, y1: int, w1: int, h1: int,
                            x2: int, y2: int, w2: int, h2: int) -> bool:
        """Check if two rectangles overlap"""
        return not (x1 + w1 <= x2 or x2 + w2 <= x1 or
                   y1 + h1 <= y2 or y2 + h2 <= y1)
    
    def auto_wrap_widgets(self, widgets: List[GridPosition]) -> List[GridPosition]:
        """
        Automatically reposition widgets to prevent overlap
        Uses a greedy algorithm to place widgets
        
        Args:
            widgets: List of widget positions
        
        Returns:
            List of repositioned widgets
        """
        sorted_widgets = sorted(widgets, key=lambda w: (w.y, w.x))
        positioned = []
        
        for widget in sorted_widgets:
            # Try to place at current position
            is_valid, _ = self.validate_position(widget)
            has_overlap, _ = self.check_overlap(positioned, widget)
            
            if is_valid and not has_overlap:
                positioned.append(widget)
            else:
                # Find next available position
                new_position = self._find_next_position(positioned, widget)
                if new_position:
                    positioned.append(new_position)
        
        return positioned
    
    def _find_next_position(self, positioned_widgets: List[GridPosition],
                            widget: GridPosition) -> Optional[GridPosition]:
        """
        Find the next available position for a widget
        Uses bottom-left algorithm (BL)
        
        Args:
            positioned_widgets: List of already positioned widgets
            widget: Widget to position
        
        Returns:
            New GridPosition or None if cannot fit
        """
        # Try each row from top to bottom
        max_y = max([w.y + w.height for w in positioned_widgets], default=0)
        
        for y in range(0, max_y + 2):
            for x in range(0, self.columns - widget.width + 1):
                test_widget = GridPosition(
                    widget_id=widget.widget_id,
                    x=x, y=y,
                    width=widget.width,
                    height=widget.height
                )
                
                is_valid, _ = self.validate_position(test_widget)
                has_overlap, _ = self.check_overlap(positioned_widgets, test_widget)
                
                if is_valid and not has_overlap:
                    return test_widget
        
        return None
    
    def calculate_grid_height(self, widgets: List[GridPosition]) -> int:
        """
        Calculate total grid height needed
        
        Args:
            widgets: List of positioned widgets
        
        Returns:
            Total height in grid units
        """
        if not widgets:
            return 0
        
        max_bottom = max(w.y + w.height for w in widgets)
        return max_bottom
    
    def get_responsive_layout(self, widgets: List[GridPosition],
                             from_columns: int, to_columns: int) -> List[GridPosition]:
        """
        Convert layout from one grid size to another
        
        Args:
            widgets: List of widget positions
            from_columns: Original number of columns
            to_columns: Target number of columns
        
        Returns:
            List of repositioned widgets for new grid
        """
        if from_columns == to_columns:
            return widgets
        
        # Scale positions proportionally
        scaled_widgets = []
        scale_factor = to_columns / from_columns
        
        for widget in widgets:
            scaled_widget = GridPosition(
                widget_id=widget.widget_id,
                x=int(widget.x * scale_factor),
                y=widget.y,
                width=max(1, int(widget.width * scale_factor)),
                height=widget.height
            )
            scaled_widgets.append(scaled_widget)
        
        # Reposition to avoid overlaps
        return self.auto_wrap_widgets(scaled_widgets)
    
    def validate_layout(self, widgets: List[GridPosition]) -> Tuple[bool, List[str]]:
        """
        Validate an entire layout
        
        Args:
            widgets: List of widget positions to validate
        
        Returns:
            Tuple of (is_valid, list_of_errors)
        """
        errors = []
        
        for widget in widgets:
            is_valid, error = self.validate_position(widget)
            if not is_valid:
                errors.append(f"Widget {widget.widget_id}: {error}")
        
        # Check for overlaps
        for i, widget1 in enumerate(widgets):
            for widget2 in widgets[i + 1:]:
                if self._rectangles_overlap(
                    widget1.x, widget1.y, widget1.width, widget1.height,
                    widget2.x, widget2.y, widget2.width, widget2.height
                ):
                    errors.append(f"Widgets {widget1.widget_id} and {widget2.widget_id} overlap")
        
        return len(errors) == 0, errors
>>>>>>> 8477372561a78192a9ac3e0382cd283fdef14b77
