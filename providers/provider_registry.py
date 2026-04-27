class ProviderRegistry:
    _providers = {}

    @classmethod
    def register(cls, category: str, name: str, provider_class):
        if category not in cls._providers:
            cls._providers[category] = {}
        cls._providers[category][name] = provider_class

    @classmethod
    def get_provider(cls, category: str, name: str):
        return cls._providers.get(category, {}).get(name)

    @classmethod
    def get_all(cls, category: str):
        return cls._providers.get(category, {})

def register_provider(category: str, name: str):
    def decorator(cls):
        ProviderRegistry.register(category, name, cls)
        return cls
    return decorator
