import pytest
from src.model.game_enemy.cat_enemy import CatEnemy
from src.model.wave.wave import Wave
from src.model.ia_strategy.neutral_strategy import NeutralStrategy


def test_enemy_death_notifies_observer():
    """Test that when an enemy dies, the observer is notified"""
    enemy = CatEnemy(hp=10, ap=5, pos=(0, 0))
    
    # Track if enemyDied was called
    death_notifications = []
    
    class MockObserver:
        def treasureReached(self):
            pass
        
        def enemyDied(self, dead_enemy: CatEnemy):
            death_notifications.append(dead_enemy)
    
    observer = MockObserver()
    enemy.addObserver(observer)
    
    # Enemy takes damage but survives
    enemy.applyDamage(5)
    assert len(death_notifications) == 0, "Observer should not be notified yet"
    assert enemy.getHp() == 5
    
    # Enemy takes lethal damage
    enemy.applyDamage(5)
    assert len(death_notifications) == 1, "Observer should be notified of death"
    assert enemy.getHp() == 0
    assert death_notifications[0] is enemy, "Observer should receive the dead enemy"


def test_wave_receives_enemy_death_notification():
    """Test that Wave is notified when an enemy dies and removes them from the list"""
    strategy = NeutralStrategy()
    wave = Wave(strategy, 0, [(0, 0)])  # Wave 0 has fewer enemies
    
    if wave._enemies:
        enemy = wave._enemies[0]
        initial_count = len(wave._enemies)
        initial_hp = enemy.getHp()
        
        # Kill the enemy
        enemy.applyDamage(initial_hp)
        
        # Wave should have removed the enemy from its list
        assert len(wave._enemies) == initial_count - 1, "Wave should remove dead enemy from list"
        assert enemy not in wave._enemies, "Dead enemy should not be in wave's enemies list"


def test_multiple_observers_notified_on_death():
    """Test that all observers are notified when enemy dies"""
    enemy = CatEnemy(hp=10, ap=5, pos=(0, 0))
    
    notifications = []
    
    class Observer1:
        def treasureReached(self):
            pass
        
        def enemyDied(self, dead_enemy):
            notifications.append(("observer1", dead_enemy))
    
    class Observer2:
        def treasureReached(self):
            pass
        
        def enemyDied(self, dead_enemy):
            notifications.append(("observer2", dead_enemy))
    
    enemy.addObserver(Observer1())
    enemy.addObserver(Observer2())
    
    # Kill the enemy
    enemy.applyDamage(enemy.getHp())
    
    assert len(notifications) == 2, "Both observers should be notified"
    assert notifications[0][0] == "observer1"
    assert notifications[1][0] == "observer2"
    assert notifications[0][1] is enemy, "First observer should receive dead enemy"
    assert notifications[1][1] is enemy, "Second observer should receive dead enemy"
