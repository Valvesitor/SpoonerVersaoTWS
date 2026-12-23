-- Migrate only Spooner projects and favourites into the renamed local resource.
-- Never write to or delete data under a different resource namespace.
local migrationKey = 'forgeped_migration_v1'
local attempted = false

local function copyRecord(resource, key)
    if GetResourceKvpString(key) ~= nil then
        return 0
    end
    local value = GetExternalKvpString(resource, key)
    if type(value) ~= 'string' then
        return 0
    end
    local valid, decoded = pcall(json.decode, value)
    if not valid or type(decoded) ~= 'table' then
        return 0
    end
    SetResourceKvp(key, value)
    return 1
end

function ForgePedMigrateLegacyStorage(force)
    if GetCurrentResourceName() ~= 'forgeped_spooner' then return end
    if not force and (attempted or GetResourceKvpString(migrationKey)) then return end
    attempted = true
    if type(StartFindExternalKvp) ~= 'function' or type(GetExternalKvpString) ~= 'function' then
        print('[ForgePed Spooner] Migração automática indisponível. Importe seu Spooner Backup pelo menu J.')
        return
    end
    local count, complete = 0, true
    for _, resource in ipairs({'spooni_spooner', 'spooner'}) do
        local handle = nil
        local ok, result = pcall(function()
            handle = StartFindExternalKvp(resource, 'DB_')
            if type(handle) ~= 'number' or handle < 0 then error('KVP indisponível') end
            local copied = 0
            while true do
                local key = FindKvp(handle)
                if not key then break end
                if type(key) == 'string' and string.sub(key, 1, 3) == 'DB_' and #key > 3 then
                    copied = copied + copyRecord(resource, key)
                end
            end
            copied = copied + copyRecord(resource, 'favourites')
            return copied
        end)
        if type(handle) == 'number' and handle >= 0 then
            pcall(EndFindKvp, handle)
        end
        if ok then count = count + result else complete = false end
    end
    if complete then
        SetResourceKvp(migrationKey, '1')
        print(('[ForgePed Spooner] Migração concluída: %d registros locais copiados.'):format(count))
    else
        print('[ForgePed Spooner] Migração parcial/indisponível. Os dados antigos foram preservados. Use Spooner Backup se necessário.')
    end
end

RegisterCommand('forgeped_spooner_migrate', function()
    ForgePedMigrateLegacyStorage(true)
end, false)
