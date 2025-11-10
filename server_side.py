import asyncio

clients = {}


async def handle_client(reader, writer):
    addr = writer.get_extra_info('peername')
    clients[addr] = writer
    print(f'{addr} has connected.')
    print(clients)

    try:
        while True:
            data = await reader.read(100)
            if not data:
                break
            print(f'Recv: {data.decode()} from {writer}.')

            for other_addr, other_writer in clients.items():
                if other_addr != addr:
                    other_writer.write(data)
                    await other_writer.drain()

    except ConnectionError:
        pass

    finally:
        print(f'{addr} has disconnected.')
        writer.close()
        await writer.wait_closed()



async def main():
    server = await asyncio.start_server(handle_client, '', 8888)
    async with server:
        await server.serve_forever()




if __name__ == '__main__':
    asyncio.run(main())